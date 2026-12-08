// Render documents with MR Note (mroffice.ai) through its own open, page layout view and export UI.
// node tools/render/mroffice.mjs <quirekit-repo> <out-dir> <file.docx>...
// Export needs an account: sign in with tools/render/login.mjs (profile mroffice), which saves the session cookies
// to .profiles/mroffice.state.json. Each opened file is
// added to that account's library.
import { createRequire } from 'node:module'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { basename, join, resolve } from 'node:path'
import { execFile } from 'node:child_process'
import { promisify } from 'node:util'

const [repoArg, outArg, ...files] = process.argv.slice(2)
const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
const URL = 'https://mroffice.ai/'
const exec = promisify(execFile)
// Other open document tabs keep their sheets in the DOM, hidden; only the visible ones belong to this document.
const SHEET = 'article.page-sheet >> visible=true'

const BENCH_TAB = /^关闭「(C\d{2}-|GW\d{2}|PA\d{2})/

/**
 * Close the tabs of benchmark documents, matched by their file names only.
 * @param {import('@playwright/test').Page} page Workspace page.
 * @returns {Promise<void>}
 */
async function closeBenchTabs(page) {
  for (let n = 0; n < 40; n++) {
    const close = page.getByRole('button', { name: BENCH_TAB })
    if (!await close.count()) return
    await close.last().click({ timeout: 5000 }).catch(() => {})
    await page.waitForTimeout(400)
  }
}

/**
 * The first characters of a DOCX body, without white space, used to recognise the document on screen.
 * @param {string} file DOCX path.
 * @returns {Promise<string>} Up to 10 characters.
 */
async function firstText(file) {
  const { stdout } = await exec('unzip', ['-p', file, 'word/document.xml'], { maxBuffer: 256 << 20 })
  return [...stdout.matchAll(/<w:t(?:\s[^>]*)?>([^<]*)</g)].map(m => m[1]).join('').replace(/\s+/g, '').slice(0, 10)
}

/**
 * Whether the visible editor shows the expected document.
 * @param {import('@playwright/test').Page} page Workspace page.
 * @param {string} expected First characters of the document body.
 * @returns {Promise<boolean>} True when the visible editor's text starts with them.
 */
async function shows(page, expected) {
  return page.evaluate(expected => [...document.querySelectorAll('.ProseMirror')].filter(e => e.offsetParent)
    .some(e => e.innerText.replace(/\s+/g, '').startsWith(expected)), expected)
}

/**
 * Wait until the opened document is in front; if a restored tab took the front, switch to the newest tab named after the file.
 * @param {import('@playwright/test').Page} page Workspace page.
 * @param {string} stem File name without extension.
 * @param {string} expected First characters of the document body.
 * @returns {Promise<void>}
 */
async function showDocument(page, stem, expected) {
  const deadline = Date.now() + 600000
  while (Date.now() < deadline) {
    await page.waitForTimeout(2000)
    // The editor keeps only nearby pages in the DOM, so bring the first sheet back before reading the opening words.
    await page.evaluate(() => [...document.querySelectorAll('article.page-sheet')].find(e => e.offsetParent)?.scrollIntoView({ block: 'start' }))
    await page.waitForTimeout(800)
    if (await shows(page, expected)) return
    const tab = page.getByText(new RegExp(`^${stem.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}( \\(\\d+\\))?$`)).filter({ visible: true })
    if (await tab.count()) await tab.last().click({ timeout: 5000 }).catch(() => {})
  }
  throw new Error('the opened document never came to the front')
}

/**
 * Wait until the page count and text length stop changing for 5 seconds.
 * @param {import('@playwright/test').Page} page Editor page.
 * @returns {Promise<number>} Page count.
 */
async function settle(page) {
  await page.locator(SHEET).first().waitFor({ timeout: 180000 })
  // Long documents are laid out as the view scrolls, so keep pulling the scroller to the bottom while waiting.
  await page.waitForFunction(sel => {
    const sheets = [...document.querySelectorAll(sel)].filter(e => e.offsetParent)
    const scroller = sheets[0]?.closest('.note-window-scroll')
    if (scroller) scroller.scrollTop = scroller.scrollHeight
    const editor = [...document.querySelectorAll('.ProseMirror')].find(e => e.offsetParent)
    const key = sheets.length + ':' + (editor?.innerText.length ?? 0)
    const now = performance.now()
    if (window.benchKey !== key || now - (window.benchPoll ?? now) > 1000) { window.benchKey = key; window.benchTime = now }
    window.benchPoll = now
    return sheets.length > 0 && now - window.benchTime > 8000
  }, 'article.page-sheet', { timeout: 600000, polling: 250 })
  return page.locator(SHEET).count()
}

/**
 * Export the open document through the toolbar's export menu.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} target Output path.
 * @returns {Promise<void>}
 */
async function exportWord(page, target) {
  await page.keyboard.press('Escape')
  await page.getByRole('button', { name: '导出', exact: true }).first().click()
  // Documents with tracked changes offer two Word items, keeping or accepting the revisions; the first keeps them.
  const item = page.getByText(/^Word 文档( · 保留修订记录)?$/).filter({ visible: true }).first()
  page.benchExportItem = await item.innerText().catch(() => '')
  const [file] = await Promise.all([page.waitForEvent('download', { timeout: 600000 }), item.click()])
  await file.saveAs(target)
}

/**
 * Append the benchmark marker to the first non-empty paragraph: put the caret at its end, then type.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {boolean} [atTextEnd] Click just past the line's last glyph instead of far right on the line.
 * @returns {Promise<string>} typed, or why the edit was not made.
 */
async function typeEdit(page, atTextEnd = false) {
  await page.keyboard.press('Escape')
  // The visible sheets are painted apart from the editor DOM, so click like a user: bring the first sheet into
  // view and click past the right end of its first body text line.
  const first = page.locator(SHEET).first()
  await first.scrollIntoViewIfNeeded()
  await page.waitForTimeout(800)
  const box = await first.boundingBox()
  if (!box) return 'no-page'
  // Find the first body text line in the sheet's pixels, below the header band and inside the side margins.
  const png = await first.screenshot()
  const line = await page.evaluate(async data => {
    const img = new Image(); img.src = 'data:image/png;base64,' + data; await img.decode()
    const c = document.createElement('canvas'); c.width = img.width; c.height = img.height
    const ctx = c.getContext('2d'); ctx.drawImage(img, 0, 0)
    const px = ctx.getImageData(0, 0, c.width, c.height).data
    const dark = y => { for (let x = Math.round(c.width * 0.15); x < c.width * 0.85; x++) { const i = (y * c.width + x) * 4; if (px[i] < 140 && px[i + 1] < 140 && px[i + 2] < 140) return true } return false }
    let y = Math.round(c.height * 0.09)
    while (y < c.height * 0.6 && !dark(y)) y++
    const top = y
    while (y < c.height * 0.6 && dark(y)) y++
    if (y >= c.height * 0.6) return null
    // Right end of the line's glyphs, for clicking just past the last character.
    let right = 0
    for (let row = top; row < y; row++) for (let x = Math.round(c.width * 0.15); x < c.width * 0.85; x++) {
      const i = (row * c.width + x) * 4
      if (px[i] < 140 && px[i + 1] < 140 && px[i + 2] < 140 && x > right) right = x
    }
    return { y: (top + y) / 2 / c.height, right: right / c.width }
  }, png.toString('base64'))
  if (line === null) return 'no-text-line'
  const x = atTextEnd ? box.x + box.width * line.right + 3 : box.x + box.width * 0.86
  await page.mouse.click(x, box.y + box.height * line.y)
  await page.waitForTimeout(500)
  // Where the click left the caret, recorded so a refused edit (a protected or read-only document) can be told apart.
  page.benchCaret = await page.evaluate(() => {
    const editor = [...document.querySelectorAll('.ProseMirror')].find(e => e.offsetParent)
    const sel = getSelection()
    return { editable: editor?.contentEditable, focus: document.activeElement?.tagName + '.' + String(document.activeElement?.className).slice(0, 40), caret: sel?.anchorNode?.textContent?.slice(0, 30) ?? null }
  })
  await page.keyboard.insertText('【已编辑】')
  await page.waitForTimeout(1500)
  if (process.env.DEBUG) await first.screenshot({ path: join(outArg, 'edit-debug-' + Date.now() + '.png') }).catch(() => {})
  return 'typed'
}

/**
 * Open, capture, export and edit-export one document.
 * @param {import('@playwright/test').BrowserContext} context Signed-in context.
 * @param {string} file Input DOCX path.
 * @returns {Promise<object>} Status record.
 */
async function run(context, file) {
  const stem = basename(file, '.docx'), dest = join(outArg, stem)
  await mkdir(join(dest, 'pages'), { recursive: true })
  const status = { file: basename(file), product: 'mroffice' }
  const page = await context.newPage()
  try {
    await page.goto(URL, { waitUntil: 'domcontentloaded', timeout: 90000 })
    await page.locator('input[type=file]').last().waitFor({ state: 'attached', timeout: 60000 })
    await page.getByRole('button', { name: '拒绝非必要' }).click({ timeout: 5000 }).catch(() => {})
    // The workspace restores benchmark documents left open by earlier runs, a few seconds after load. Close those
    // tabs (only benchmark file names, never the account owner's own tabs) so this document's sheets stand alone.
    await page.waitForTimeout(6000)
    await closeBenchTabs(page)
    const expected = await firstText(file)
    const started = Date.now()
    // Open through the home page's 打开文件 card: other tabs (the calendar, for one) have file inputs of their own.
    await page.getByText('首页', { exact: true }).filter({ visible: true }).first().click()
    const [chooser] = await Promise.all([page.waitForEvent('filechooser', { timeout: 30000 }), page.getByText('打开文件', { exact: true }).filter({ visible: true }).first().click()])
    await chooser.setFiles(file)
    await showDocument(page, stem, expected)
    let pages = await settle(page)
    status.openSeconds = Math.round((Date.now() - started) / 100) / 10
    status.pageLabel = await page.getByText(/第 \d+ 页，共 \d+ 页/).first().innerText().catch(() => '')
    await page.evaluate(() => document.activeElement?.blur())
    for (let i = 0; i < pages; i++) {
      // Sheets can be re-created while scrolling, so look sheet i up afresh each time, bring it to the top of the
      // viewport and capture its current box instead of holding an element handle.
      let clip = null, last = null
      for (let attempt = 0; attempt < 5 && !clip; attempt++) {
        await page.evaluate(i => [...document.querySelectorAll('article.page-sheet')].filter(e => e.offsetParent)[i]?.scrollIntoView({ block: 'start' }), i)
        await page.waitForTimeout(400 + attempt * 600)
        last = await page.evaluate(i => {
          const sheets = [...document.querySelectorAll('article.page-sheet')].filter(e => e.offsetParent)
          const r = sheets[i]?.getBoundingClientRect()
          return { count: sheets.length, viewport: innerHeight, box: r && { x: r.left, y: r.top, width: r.width, height: r.height } }
        }, i)
        const box = last.box
        if (box && box.y >= -1 && box.y + box.height <= last.viewport + 1) clip = box
      }
      // The editor can repaginate after settling; when the document has fewer sheets now, stop at its new end.
      if (!clip && last?.count <= i) { status.repaginated = { settled: pages, now: last.count }; pages = i; break }
      if (!clip) throw new Error(`sheet ${i + 1} of ${pages} could not be brought into view: ${JSON.stringify(last)}`)
      await page.screenshot({ path: join(dest, 'pages', `p${String(i + 1).padStart(2, '0')}.png`), clip })
    }
    await exportWord(page, join(dest, 'export.docx'))
    // Never type into a document other than the one just opened.
    // Tabs restored late can take the front; switch back and check again before typing.
    await showDocument(page, stem, expected)
    status.edited = await typeEdit(page)
    if (status.edited === 'typed') {
      await exportWord(page, join(dest, 'export-edited.docx'))
      // Hidden tabs keep other editors in the DOM, so the exported file is the reliable check of the edit.
      const { stdout } = await exec('unzip', ['-p', join(dest, 'export-edited.docx'), 'word/document.xml'], { maxBuffer: 256 << 20 })
      status.edited = stdout.includes('【已编辑】') ? 'ok' : 'not-in-export'
      if (status.edited !== 'ok') {
        status.caret = page.benchCaret
        // Some first lines take no caret far right of the text; try once more just past the last character.
        await showDocument(page, stem, expected)
        if (await typeEdit(page, true) === 'typed') {
          await exportWord(page, join(dest, 'export-edited.docx'))
          const again = await exec('unzip', ['-p', join(dest, 'export-edited.docx'), 'word/document.xml'], { maxBuffer: 256 << 20 })
          if (again.stdout.includes('【已编辑】')) status.edited = 'ok-at-text-end'
          else status.caretAtTextEnd = page.benchCaret
        }
      }
    }
    status.exportItem = page.benchExportItem
    Object.assign(status, { status: 'ok', pages })
    // Close the document tab so the workspace does not keep every tested file open.
    await page.getByRole('button', { name: BENCH_TAB }).last().click({ timeout: 5000 }).catch(() => {})
  } catch (error) {
    if (process.env.DEBUG) await page.screenshot({ path: join(dest, 'fail.png') }).catch(() => {})
    Object.assign(status, { status: 'failed', error: String(error.message).slice(0, 300) })
  } finally {
    await page.close()
  }
  await writeFile(join(dest, 'status.json'), JSON.stringify(status, null, 2) + '\n')
  console.log(JSON.stringify(status))
  return status
}

const profile = resolve(import.meta.dirname, '../../.profiles/mroffice')
// The sign-in window may still hold the profile, so use a plain context with the session cookies it saved.
const browser = await chromium.launch({ headless: !process.env.HEADED })
// Sign-in state saved by login.mjs while the sign-in window was open: cookies and the site's local storage.
const state = JSON.parse(await readFile(profile + '.state.json', 'utf8').catch(() => '{"cookies":[],"origins":[]}'))
const context = await browser.newContext({ viewport: { width: 1500, height: 2200 }, deviceScaleFactor: 1.5, locale: 'zh-CN', acceptDownloads: true, storageState: state })
// Without the save-file picker the export falls back to an ordinary browser download.
await context.addInitScript(() => { delete window.showSaveFilePicker })
try {
  for (const file of files) {
    await run(context, resolve(file))
    // Keep the tokens the site refreshed during this document, so the sign-in outlives the original window.
    await context.storageState({ path: profile + '.state.json' }).catch(() => {})
  }
} finally {
  await browser.close()
}
