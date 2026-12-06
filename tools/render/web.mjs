// Render documents with browser-based editors through their own open, page view and export UI.
// node tools/render/web.mjs <product> <quirekit-repo> <out-dir> <file.docx>...
// Writes <out-dir>/<stem>/pages/pNN.png, export.docx, export-edited.docx and status.json, matching tools/render/local.py.
// Only public test files may be sent to hosted products.
import { createRequire } from 'node:module'
import { mkdir, writeFile } from 'node:fs/promises'
import { basename, join, resolve } from 'node:path'

const [product, repoArg, outArg, ...files] = process.argv.slice(2)
const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')

/**
 * Per-product adapter: how to open a file, find its pages and export DOCX.
 * @type {Record<string, {url: string, version: string, open: Function, pages: string, exportDocx: Function, firstText: string}>}
 */
const PRODUCTS = {
  'docx-editor': {
    url: 'https://www.docx-editor.dev/editor',
    pages: '.docx-page',
    firstText: '.docx-page-content',
    async open(page, file) {
      await page.locator('input[type=file][accept*=docx]').first().setInputFiles(file)
    },
    async exportDocx(page) {
      await page.getByText('Export', { exact: true }).click()
      await page.getByRole('menuitem').filter({ hasText: 'DOCX document' }).click()
    },
  },
}

/**
 * Wait until the number and size of rendered pages stop changing.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} selector Page selector.
 * @returns {Promise<number>} Settled page count.
 */
async function settle(page, selector) {
  await page.waitForFunction(sel => {
    const pages = [...document.querySelectorAll(sel)]
    const key = pages.map(p => p.offsetWidth + 'x' + p.offsetHeight + ':' + p.textContent.length).join('|')
    if (window.benchKey !== key) { window.benchKey = key; window.benchTime = performance.now() }
    return pages.length > 0 && performance.now() - window.benchTime > 2500
  }, selector, { timeout: 180000, polling: 250 })
  return page.locator(selector).count()
}

/**
 * Hide or restore fixed and sticky chrome (toolbars, banners) that would overlap page screenshots.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} selector Page selector; elements containing pages are kept.
 * @param {boolean} hidden Whether to hide.
 * @returns {Promise<void>}
 */
async function chrome(page, selector, hidden) {
  await page.evaluate(({ sel, hidden }) => {
    if (!hidden) { for (const el of document.querySelectorAll('[data-bench-hidden]')) { el.style.visibility = ''; el.removeAttribute('data-bench-hidden') } return }
    for (const el of document.querySelectorAll('body *')) {
      const pos = getComputedStyle(el).position
      if ((pos === 'fixed' || pos === 'sticky') && !el.querySelector(sel) && !el.closest(sel)) {
        el.style.visibility = 'hidden'; el.setAttribute('data-bench-hidden', '')
      }
    }
  }, { sel: selector, hidden })
}

/**
 * Click at the end of the first non-empty line and type the benchmark's edit marker.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} container Selector of the first page's content box.
 * @returns {Promise<string>} ok, or why the caret could not be placed.
 */
async function typeEdit(page, container) {
  const point = await page.evaluate(sel => {
    const root = document.querySelector(sel)
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT)
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      if (!n.textContent.trim()) continue
      // The end of the first block that holds text: the edit goes at the end of the first non-empty paragraph.
      const block = n.parentElement.closest('p, [data-block], [class*=paragraph]') || n.parentElement
      const range = document.createRange(); range.selectNodeContents(block)
      const rects = [...range.getClientRects()].filter(r => r.width > 0)
      const last = rects[rects.length - 1]
      return last ? { x: last.right - 1, y: last.top + last.height / 2 } : null
    }
    return null
  }, container)
  if (!point) return 'no-text'
  await page.mouse.click(point.x, point.y)
  await page.keyboard.press('End')
  await page.keyboard.insertText('【已编辑】')
  await page.waitForTimeout(1000)
  return 'ok'
}

/**
 * Export the current document as DOCX to a path.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {object} adapter Product adapter.
 * @param {string} target Output path.
 * @returns {Promise<void>}
 */
async function exportTo(page, adapter, target) {
  const [download] = await Promise.all([page.waitForEvent('download', { timeout: 120000 }), adapter.exportDocx(page)])
  await download.saveAs(target)
}

/**
 * Open, render, export and edit-export one document.
 * @param {import('@playwright/test').Browser} browser Shared browser.
 * @param {object} adapter Product adapter.
 * @param {string} file Input DOCX path.
 * @returns {Promise<object>} Status record.
 */
async function run(browser, adapter, file) {
  const stem = basename(file, '.docx'), dest = join(outArg, stem)
  await mkdir(join(dest, 'pages'), { recursive: true })
  const context = await browser.newContext({ viewport: { width: 1500, height: 1100 }, deviceScaleFactor: 1.5, acceptDownloads: true })
  const status = { file: basename(file), product }
  try {
    const page = await context.newPage()
    await page.goto(adapter.url, { waitUntil: 'load', timeout: 90000 })
    await page.waitForTimeout(3000)
    const started = Date.now()
    await adapter.open(page, file)
    await page.waitForTimeout(2000)
    const count = await settle(page, adapter.pages)
    status.openSeconds = Math.round((Date.now() - started) / 100) / 10
    await chrome(page, adapter.pages, true)
    for (let i = 0; i < count; i++) {
      const sheet = page.locator(adapter.pages).nth(i)
      await sheet.scrollIntoViewIfNeeded()
      await page.waitForTimeout(150)
      // Lift the page above the editor's scroll container so the whole sheet is visible, then put it back.
      const saved = await sheet.evaluate(el => {
        for (const other of document.querySelectorAll('body *')) {
          if (!other.contains(el) && !el.contains(other)) { other.style.visibility = 'hidden'; other.setAttribute('data-bench-hidden', '') }
        }
        const s = el.getAttribute('style'); Object.assign(el.style, { position: 'fixed', top: '0', left: '0', zIndex: '2147483647', margin: '0' }); return s
      })
      await page.waitForTimeout(100)
      await sheet.screenshot({ path: join(dest, 'pages', `p${String(i + 1).padStart(2, '0')}.png`) })
      await sheet.evaluate((el, s) => s === null ? el.removeAttribute('style') : el.setAttribute('style', s), saved)
      await chrome(page, adapter.pages, false)
    }
    await chrome(page, adapter.pages, false)
    await exportTo(page, adapter, join(dest, 'export.docx'))
    await page.locator(adapter.pages).first().scrollIntoViewIfNeeded()
    status.edited = await typeEdit(page, adapter.firstText)
    if (status.edited === 'ok') await exportTo(page, adapter, join(dest, 'export-edited.docx'))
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

const adapter = PRODUCTS[product]
if (!adapter) throw new Error(`unknown product ${product}`)
const browser = await chromium.launch({ headless: true })
try {
  for (const file of files) await run(browser, adapter, resolve(file))
} finally {
  await browser.close()
}
