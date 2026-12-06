// Render documents with JitWord (next.jitword.com) through its own import, Word view and export UI.
// node tools/render/jitword.mjs <quirekit-repo> <out-dir> <file.docx>...
// Needs the sign-in state .profiles/jitword.state.json saved by tools/render/login.mjs. Each import creates a
// document in that account. JitWord's Word view is one continuous sheet without page breaks, so it is captured
// as A4-height slices pages/pNN.png for side-by-side judging.
import { createRequire } from 'node:module'
import { mkdir, writeFile } from 'node:fs/promises'
import { basename, join, resolve } from 'node:path'

const [repoArg, outArg, ...files] = process.argv.slice(2)
const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
const ENTRY = 'https://next.jitword.com/px-editor/entry'
const PROFILE = resolve(import.meta.dirname, '../../.profiles/jitword')

/**
 * Wait until the sheet has text and its height and text length stop changing for 5 seconds.
 * @param {import('@playwright/test').Page} page Editor page.
 * @returns {Promise<void>}
 */
async function settle(page) {
  await page.locator('.word-view-page').first().waitFor({ timeout: 120000 })
  await page.waitForFunction(() => {
    const sheet = document.querySelector('.word-view-page')
    const key = sheet.getBoundingClientRect().height + ':' + sheet.innerText.length
    const now = performance.now()
    if (window.benchKey !== key) { window.benchKey = key; window.benchTime = now }
    return sheet.innerText.trim().length > 20 && now - window.benchTime > 5000
  }, null, { timeout: 600000, polling: 250 })
}

/**
 * Export the open document as Word through the 导出 tab.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} target Output path.
 * @returns {Promise<void>}
 */
async function exportWord(page, target) {
  await page.getByText('导出', { exact: true }).first().click()
  const [file] = await Promise.all([page.waitForEvent('download', { timeout: 180000 }), page.getByText('Word', { exact: true }).first().click()])
  await file.saveAs(target)
}

const BLOCKS = '.ProseMirror p,.ProseMirror h1,.ProseMirror h2,.ProseMirror h3,.ProseMirror h4,.ProseMirror h5,.ProseMirror h6'

/**
 * Bring the first non-empty block into view and locate a point just inside its last character.
 * Long documents take a while to settle after scrolling back up, so measure again until the point is in the viewport.
 * @param {import('@playwright/test').Page} page Editor page.
 * @returns {Promise<{x: number, y: number} | null>} Viewport point, or null when there is no such block or it never came into view.
 */
async function lastCharPoint(page) {
  for (let tries = 0; tries < 10; tries++) {
    const point = await page.evaluate(sel => {
      const block = [...document.querySelectorAll(sel)].find(e => e.innerText.trim())
      if (!block) return { none: true }
      block.scrollIntoView({ block: 'center' })
      return null
    }, BLOCKS)
    if (point?.none) return null
    await page.waitForTimeout(800)
    const measured = await page.evaluate(sel => {
      const block = [...document.querySelectorAll(sel)].find(e => e.innerText.trim())
      const walker = document.createTreeWalker(block, NodeFilter.SHOW_TEXT)
      let last = null
      while (walker.nextNode()) if (walker.currentNode.textContent.trim()) last = walker.currentNode
      const range = document.createRange()
      range.setStart(last, last.textContent.length - 1); range.setEnd(last, last.textContent.length)
      const r = range.getBoundingClientRect()
      return { x: r.right - 1, y: r.top + r.height / 2, inView: r.top > 0 && r.bottom < innerHeight }
    }, BLOCKS)
    if (measured.inView) return measured
  }
  return null
}

/**
 * Append the benchmark marker to the first non-empty paragraph: click just past its last character, then type.
 * @param {import('@playwright/test').Page} page Editor page.
 * @returns {Promise<string>} ok, or why the edit was not made.
 */
async function typeEdit(page) {
  const firstText = () => page.evaluate(sel => [...document.querySelectorAll(sel)].find(e => e.innerText.trim())?.innerText ?? '', BLOCKS)
  // Menus or toasts left by the export can swallow the first click, so retry until the caret is in the text.
  for (let attempt = 0; attempt < 3; attempt++) {
    await page.keyboard.press('Escape')
    const point = await lastCharPoint(page)
    if (!point) return 'no-paragraph-in-view'
    await page.mouse.click(point.x, point.y)
    await page.waitForTimeout(300)
    if (!await page.evaluate(() => document.activeElement?.classList.contains('ProseMirror'))) continue
    await page.keyboard.press('End')
    await page.keyboard.insertText('【已编辑】')
    await page.waitForTimeout(1500)
    if ((await firstText()).includes('【已编辑】')) return 'ok'
  }
  return 'not-inserted'
}

/**
 * Move the imported benchmark document to the recycle bin, so a free account stays under its document limit.
 * Only an exact benchmark file title is matched, never the account owner's own documents.
 * @param {import('@playwright/test').Page} entry Document centre page.
 * @param {string} title Document title, the input file's stem.
 * @returns {Promise<boolean>} Whether a document was moved.
 */
async function recycle(entry, title) {
  await entry.goto(ENTRY, { waitUntil: 'networkidle', timeout: 90000 })
  await entry.waitForTimeout(1500)
  const name = entry.getByText(title, { exact: true }).last()
  if (!await name.count()) return false
  const card = entry.locator('div', { has: name }).filter({ hasText: '由 ' }).last()
  await card.hover()
  await card.getByRole('button').first().click()
  await entry.locator('text=删除 >> visible=true').last().click()
  await entry.getByText(`确定要将「${title}」移到回收站吗？`).waitFor({ timeout: 10000 })
  await entry.getByRole('button', { name: '确定' }).filter({ visible: true }).last().click()
  await entry.waitForTimeout(1200)
  return true
}

/**
 * Import, capture, export and edit-export one document.
 * @param {import('@playwright/test').BrowserContext} context Signed-in context.
 * @param {string} file Input DOCX path.
 * @returns {Promise<object>} Status record.
 */
async function run(context, file) {
  const stem = basename(file, '.docx'), dest = join(outArg, stem)
  await mkdir(join(dest, 'pages'), { recursive: true })
  const status = { file: basename(file), product: 'jitword' }
  const entry = await context.newPage()
  let page = null
  try {
    await entry.goto(ENTRY, { waitUntil: 'networkidle', timeout: 90000 })
    const started = Date.now()
    // Import opens the new document in another tab.
    const [opened] = await Promise.all([context.waitForEvent('page', { timeout: 120000 }), entry.locator('input[type=file]').first().setInputFiles(file)])
    page = opened
    await page.waitForLoadState('networkidle', { timeout: 120000 }).catch(() => {})
    await settle(page)
    status.openSeconds = Math.round((Date.now() - started) / 100) / 10
    status.url = page.url()
    status.slices = await capture(page, join(dest, 'pages'))
    await exportWord(page, join(dest, 'export.docx'))
    status.edited = await typeEdit(page)
    if (status.edited === 'ok') {
      // Export reads the saved document, so save the edit first.
      await page.getByRole('button', { name: '保存', exact: true }).first().click()
      await page.getByText('已保存').first().waitFor({ timeout: 60000 }).catch(() => {})
      await page.waitForTimeout(2000)
      await exportWord(page, join(dest, 'export-edited.docx'))
    }
    Object.assign(status, { status: 'ok', pages: 1, note: 'continuous sheet' })
  } catch (error) {
    Object.assign(status, { status: 'failed', error: String(error.message).slice(0, 300) })
  } finally {
    await page?.close().catch(() => {})
    status.recycled = await recycle(entry, stem).catch(() => false)
    await entry.close().catch(() => {})
  }
  await writeFile(join(dest, 'status.json'), JSON.stringify(status, null, 2) + '\n')
  console.log(JSON.stringify(status))
  return status
}

/**
 * Capture the continuous sheet as A4-proportioned slices, scrolling each slice into the viewport so long
 * documents never become one image too tall to encode.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} dir Output directory for pNN.png.
 * @returns {Promise<number>} Slice count.
 */
async function capture(page, dir) {
  await page.evaluate(() => document.activeElement?.blur())
  const total = await page.evaluate(() => {
    const r = document.querySelector('.word-view-page').getBoundingClientRect()
    return Math.ceil(r.height / (r.width * 297 / 210))
  })
  for (let k = 0; k < total; k++) {
    const clip = await page.evaluate(k => {
      const sheet = document.querySelector('.word-view-page')
      let scroller = sheet.parentElement
      while (scroller && !(scroller.scrollHeight > scroller.clientHeight && /auto|scroll/.test(getComputedStyle(scroller).overflowY))) scroller = scroller.parentElement
      scroller ??= document.scrollingElement
      const h = sheet.getBoundingClientRect().width * 297 / 210
      const top = scroller === document.scrollingElement ? 0 : scroller.getBoundingClientRect().top
      scroller.scrollTop += sheet.getBoundingClientRect().top + k * h - top
      const r = sheet.getBoundingClientRect()
      const y = r.top + k * h
      return { x: r.left, y, width: r.width, height: Math.min(h, r.bottom - y) }
    }, k)
    await page.waitForTimeout(400)
    await page.screenshot({ path: join(dir, `p${String(k + 1).padStart(2, '0')}.png`), clip })
  }
  return total
}

// The sign-in window may still hold the profile, so use a plain context with the sign-in state it saved.
const browser = await chromium.launch({ headless: true })
const context = await browser.newContext({ storageState: PROFILE + '.state.json', viewport: { width: 1500, height: 2400 }, deviceScaleFactor: 1.5, locale: 'zh-CN', acceptDownloads: true })
try {
  for (const file of files) {
    const status = await run(context, resolve(file))
    // A lapsed sign-in sends every later import to the login page; stop instead of failing the rest.
    if (status.status === 'failed' && /waiting for event "page"/.test(status.error)) break
  }
} finally {
  await browser.close()
}
