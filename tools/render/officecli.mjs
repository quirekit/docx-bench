// Render documents with OfficeCLI, which has no editing UI: its own HTML preview stands in for the display,
// a resident open/close cycle is the unedited save, and `add run` is the benchmark's local edit.
// node tools/render/officecli.mjs <quirekit-repo> <out-dir> <file.docx>...
import { createRequire } from 'node:module'
import { execFile } from 'node:child_process'
import { promisify } from 'node:util'
import { copyFile, mkdir, writeFile } from 'node:fs/promises'
import { basename, join, resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const run = promisify(execFile)
const [repoArg, outArg, ...files] = process.argv.slice(2)
const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')

/**
 * Run one officecli command.
 * @param {string[]} args Command arguments.
 * @returns {Promise<string>} Standard output.
 */
async function officecli(...args) {
  const { stdout } = await run('officecli', args, { timeout: 300000, maxBuffer: 64 << 20 })
  return stdout
}

/**
 * Append the benchmark's edit marker to the first non-empty paragraph and flush to disk.
 * @param {string} docx Working copy to edit in place.
 * @returns {Promise<string>} ok, or why no paragraph was found.
 */
async function edit(docx) {
  const found = JSON.parse(await officecli('query', docx, 'p', '--json'))
  const first = found.data.results.find(p => p.text && p.text.trim())
  if (!first) return 'no-paragraph'
  await officecli('add', docx, first.path, '--type', 'run', '--prop', 'text=【已编辑】')
  await officecli('close', docx)
  return 'ok'
}

/**
 * Preview, save and edit-save one document.
 * @param {import('@playwright/test').Browser} browser Shared browser.
 * @param {string} file Input DOCX path.
 * @returns {Promise<object>} Status record.
 */
async function render(browser, file) {
  const stem = basename(file, '.docx'), dest = join(outArg, stem)
  await mkdir(join(dest, 'pages'), { recursive: true })
  const status = { file: basename(file), product: 'officecli' }
  const context = await browser.newContext({ viewport: { width: 1400, height: 1200 }, deviceScaleFactor: 1.5 })
  try {
    const started = Date.now()
    await officecli('view', file, 'html', '-o', join(dest, 'preview.html'))
    const page = await context.newPage()
    await page.goto(pathToFileURL(join(dest, 'preview.html')).href, { waitUntil: 'load', timeout: 120000 })
    await page.evaluate(() => document.fonts.ready)
    await page.waitForTimeout(1500)
    status.openSeconds = Math.round((Date.now() - started) / 100) / 10
    const sheets = page.locator('.page')
    const count = await sheets.count()
    for (let i = 0; i < count; i++) await sheets.nth(i).screenshot({ path: join(dest, 'pages', `p${String(i + 1).padStart(2, '0')}.png`) })
    // Unedited save: load the document into a resident and flush it back.
    await copyFile(file, join(dest, 'export.docx'))
    await officecli('open', join(dest, 'export.docx'))
    await officecli('save', join(dest, 'export.docx'))
    await officecli('close', join(dest, 'export.docx'))
    await copyFile(file, join(dest, 'export-edited.docx'))
    status.edited = await edit(join(dest, 'export-edited.docx'))
    Object.assign(status, { status: 'ok', pages: count })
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
  for (const file of files) await render(browser, resolve(file))
} finally {
  await browser.close()
}
