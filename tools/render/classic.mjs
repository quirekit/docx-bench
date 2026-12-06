// Render documents with the QuireKit Classic demo through its user-facing menus.
// node tools/render/classic.mjs <quirekit-repo> <out-dir> <file.docx>...
// Writes <out-dir>/<stem>/pages/pNN.png, export.docx and status.json, matching tools/render/local.py.
import { createRequire } from 'node:module'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { basename, join, resolve } from 'node:path'

const [repoArg, outArg, ...files] = process.argv.slice(2)
const url = process.env.CLASSIC_URL || 'http://127.0.0.1:5173/'
const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
const DOCX = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'

/**
 * Open a menu path such as 菜单 → 导入 → Word 文档.
 * @param {import('@playwright/test').Page} page Classic page.
 * @param {string} group Top menu item.
 * @param {RegExp} leaf Leaf item label.
 * @returns {Promise<import('@playwright/test').Locator>} The leaf item.
 */
async function menu(page, group, leaf) {
  await page.getByRole('button', { name: '菜单', exact: true }).click()
  await page.getByRole('menuitem', { name: group, exact: true }).hover()
  return page.getByRole('menuitem', { name: leaf })
}

/**
 * Wait until the page count and page geometry stop changing.
 * @param {import('@playwright/test').Page} page Classic page.
 * @returns {Promise<number>} Settled page count.
 */
async function settle(page) {
  await page.evaluate(() => document.fonts.ready)
  await page.waitForFunction(() => {
    const sheets = [...document.querySelectorAll('[data-qk-page-placeholder]')]
    const key = sheets.map(s => s.style.width + 'x' + s.style.height).join('|')
    const now = performance.now()
    // Large documents lay out in long main-thread slices; a poll delayed by such a slice restarts the window.
    if (window.benchKey !== key || now - (window.benchPoll ?? now) > 1000) { window.benchKey = key; window.benchTime = now }
    window.benchPoll = now
    return sheets.length > 0 && now - window.benchTime > 5000
  }, null, { timeout: 300000, polling: 250 })
  return page.evaluate(() => document.querySelectorAll('[data-qk-page-placeholder]').length)
}

/**
 * Screenshot one page with every layer the user sees (content, revision marks, overlays).
 * The viewport is taller than a page, so a page scrolled to the top of the editor is fully visible.
 * @param {import('@playwright/test').Page} page Classic page.
 * @param {number} index Zero-based page index.
 * @returns {Promise<Buffer>} PNG bytes.
 */
async function capture(page, index) {
  const sheet = page.locator(`[data-qk-page-placeholder="${index}"]`)
  await sheet.evaluate(el => el.scrollIntoView({ block: 'start' }))
  await page.waitForFunction(i => {
    const sheet = document.querySelector(`[data-qk-page-placeholder="${i}"]`)
    const canvas = document.querySelector(`.qk-canvas-editor__page[data-qk-page="${i}"] canvas[data-qk-surface="content"]`)
    return sheet?.dataset.qkPageReady === 'true' && canvas?.width > 0
  }, index, { timeout: 30000 })
  await page.waitForTimeout(250)
  return sheet.screenshot()
}

/**
 * Apply the benchmark's local edit, typing 【已编辑】 at the end of the first non-empty paragraph, then export.
 * The caret is placed through the editor API; the text itself goes through keyboard input like a user's typing.
 * @param {import('@playwright/test').Page} page Classic page.
 * @param {string} target Output DOCX path.
 * @returns {Promise<string>} ok, or the reason the edit could not be made.
 */
async function editAndExport(page, target) {
  // Clicking the page gives the input proxy focus the way a user does; the API focus call alone does not.
  await page.evaluate(() => document.querySelector('[data-qk-page-placeholder="0"]').scrollIntoView({ block: 'start' }))
  const box = await page.locator('[data-qk-page-placeholder="0"]').boundingBox()
  for (const y of [0.5, 0.12, 0.3]) {
    await page.mouse.click(box.x + box.width / 2, box.y + box.height * y)
    if (await page.evaluate(() => document.activeElement?.classList.contains('qk-canvas-editor__input-proxy'))) break
  }
  const placed = await page.evaluate(() => {
    const editor = window.classicEditor?.editorValue
    if (!editor) return 'no-editor-handle'
    let end = -1
    editor.state.doc.descendants((node, pos) => {
      if (end >= 0) return false
      if (node.isTextblock && node.textContent.trim()) { end = pos + node.nodeSize - 1; return false }
      return true
    })
    if (end < 0) return 'no-paragraph'
    editor.commands.setTextSelection(end)
    return document.activeElement?.classList.contains('qk-canvas-editor__input-proxy') ? 'ok' : 'input-not-focused'
  })
  if (placed !== 'ok') return placed
  await page.keyboard.insertText('【已编辑】')
  await page.waitForTimeout(800)
  const item = await menu(page, '导出', /^Word 文档/)
  const [download] = await Promise.all([page.waitForEvent('download', { timeout: 120000 }), item.click()])
  await download.saveAs(target)
  return 'ok'
}

/**
 * Export the unedited document as PDF through 导出 → PDF 文档, for the PDF export dimension.
 * A failure is recorded rather than failing the whole document.
 * @param {import('@playwright/test').Page} page Classic page.
 * @param {string} target Output path.
 * @returns {Promise<string>} ok, or the error message.
 */
async function exportPdf(page, target) {
  try {
    const started = Date.now()
    const item = await menu(page, '导出', /^PDF 文档/)
    const [download] = await Promise.all([page.waitForEvent('download', { timeout: 300000 }), item.click()])
    await download.saveAs(target)
    return `ok ${Math.round((Date.now() - started) / 100) / 10}s`
  } catch (error) {
    await page.keyboard.press('Escape')
    return String(error.message).slice(0, 200)
  }
}

/**
 * Import, render every page and export one document.
 * @param {import('@playwright/test').Browser} browser Shared browser.
 * @param {string} file Input DOCX path.
 * @returns {Promise<object>} Status record.
 */
async function run(browser, file) {
  const stem = basename(file, '.docx'), dest = join(outArg, stem)
  await mkdir(join(dest, 'pages'), { recursive: true })
  const context = await browser.newContext({ viewport: { width: 1600, height: 1500 }, deviceScaleFactor: 1.5, locale: 'zh-CN', acceptDownloads: true })
  const status = { file: basename(file), product: 'quirekit-classic' }
  try {
    const page = await context.newPage()
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 })
    await page.locator('.qk-classic-editor').waitFor({ timeout: 60000 })
    const started = Date.now()
    const item = await menu(page, '导入', /^Word 文档/)
    const [chooser] = await Promise.all([page.waitForEvent('filechooser'), item.click()])
    await chooser.setFiles({ name: basename(file), mimeType: DOCX, buffer: await readFile(file) })
    await page.waitForFunction(name => document.title.includes(name.replace(/\.docx$/, '')) || true, basename(file))
    await page.waitForTimeout(1500)
    const pages = await settle(page)
    status.openSeconds = Math.round((Date.now() - started) / 100) / 10
    await page.evaluate(() => document.activeElement?.blur())
    for (let i = 0; i < pages; i++) await writeFile(join(dest, 'pages', `p${String(i + 1).padStart(2, '0')}.png`), await capture(page, i))
    const exportItem = await menu(page, '导出', /^Word 文档/)
    const [download] = await Promise.all([page.waitForEvent('download', { timeout: 120000 }), exportItem.click()])
    await download.saveAs(join(dest, 'export.docx'))
    status.pdf = await exportPdf(page, join(dest, 'export.pdf'))
    status.edited = await editAndExport(page, join(dest, 'export-edited.docx'))
    Object.assign(status, { status: 'ok', pages })
  } catch (error) {
    Object.assign(status, { status: 'failed', error: String(error.message).slice(0, 300) })
  } finally {
    await context.close()
  }
  await writeFile(join(dest, 'status.json'), JSON.stringify(status, null, 2) + '\n')
  console.log(JSON.stringify(status))
  return status
}

const browser = await chromium.launch({ headless: true })
try {
  for (const file of files) await run(browser, resolve(file))
} finally {
  await browser.close()
}
