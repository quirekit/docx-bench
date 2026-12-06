// Render documents with Univer's public import/export compatibility page (office.univer.ai/exchange).
// node tools/render/univer.mjs <quirekit-repo> <out-dir> <file.docx>...
// Univer paints the document on one virtualised canvas, so pages are captured by scrolling: each viewport
// screenshot is scanned for a complete white page between grey gaps, cropped, and the view is scrolled so the
// next page lands where the last one started. Only public test files are uploaded.
import { createRequire } from 'node:module'
import { mkdir, writeFile } from 'node:fs/promises'
import { basename, join, resolve } from 'node:path'

const [repoArg, outArg, ...files] = process.argv.slice(2)
const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
const URL = 'https://office.univer.ai/exchange'
const SCALE = 1.5

/**
 * Find complete pages in a screenshot. Pages are separated by the grey canvas background: a row is a gap when
 * every pixel across the middle span has the background colour, so page content (pictures, shading) never splits
 * a page. Runs in the analyser page so no image library is needed.
 * @param {import('@playwright/test').Page} analyser Blank helper page.
 * @param {Buffer} png Viewport screenshot.
 * @param {number} column X in device pixels at the horizontal centre of the canvas.
 * @param {{top: number, bottom: number, left: number}} area Canvas bounds in device pixels.
 * @returns {Promise<{top: number, bottom: number, left: number, right: number}[]>} Device-pixel boxes.
 */
async function findPages(analyser, png, column, area) {
  return analyser.evaluate(async ({ data, column, area }) => {
    const img = new Image(); img.src = 'data:image/png;base64,' + data; await img.decode()
    const c = document.createElement('canvas'); c.width = img.width; c.height = img.height
    const ctx = c.getContext('2d'); ctx.drawImage(img, 0, 0)
    const px = ctx.getImageData(0, 0, c.width, c.height).data
    const at = (x, y) => { const i = (y * c.width + x) * 4; return [px[i], px[i + 1], px[i + 2]] }
    const bg = at(area.left + 6, area.top + 6)
    const isBg = (x, y) => { const p = at(x, y); return Math.abs(p[0] - bg[0]) + Math.abs(p[1] - bg[1]) + Math.abs(p[2] - bg[2]) < 6 }
    const gap = y => { for (let x = column - 150; x <= column + 150; x += 3) if (!isBg(x, y)) return false; return true }
    const boxes = []
    let start = -1
    for (let y = area.top + 1; y < area.bottom - 1; y++) {
      const g = gap(y)
      if (!g && start < 0) start = y
      if (g && start >= 0) {
        if (y - start > 300 && start > area.top + 2) {
          // Page sides: first non-background pixel from each canvas side, over a few rows of the page.
          let left = column, right = column
          for (const row of [start + 5, Math.round((start + y) / 2), y - 5]) {
            let l = area.left + 2; while (l < column && isBg(l, row)) l++
            let r = c.width - 30; while (r > column && isBg(r, row)) r--
            left = Math.min(left, l); right = Math.max(right, r)
          }
          boxes.push({ top: start, bottom: y, left, right: right + 1 })
        }
        start = -1
      }
    }
    return boxes
  }, { data: png.toString('base64'), column, area })
}

/**
 * Read “Page x of N” from the status bar.
 * @param {import('@playwright/test').Page} page Univer page.
 * @returns {Promise<{total: number, label: string}>} Total page count (0 if not shown) and the raw label.
 */
async function totalPages(page) {
  const label = await page.locator('button', { hasText: /Page \d+ of \d+/ }).first().evaluate(e => e.innerText, null, { timeout: 180000 })
  const match = /of (\d+)/.exec(label ?? '')
  return { total: match ? Number(match[1]) : 0, label }
}

/**
 * Download the document as DOCX.
 * @param {import('@playwright/test').Page} page Univer page.
 * @param {string} target Output path.
 * @returns {Promise<void>}
 */
async function download(page, target) {
  await page.getByRole('button', { name: 'Download' }).click()
  const [file] = await Promise.all([page.waitForEvent('download', { timeout: 120000 }), page.getByText('DOCX', { exact: true }).click()])
  await file.saveAs(target)
}

/**
 * Open, capture, export and edit-export one document.
 * @param {import('@playwright/test').Browser} browser Shared browser.
 * @param {string} file Input DOCX path.
 * @returns {Promise<object>} Status record.
 */
async function run(browser, file) {
  const stem = basename(file, '.docx'), dest = join(outArg, stem)
  await mkdir(join(dest, 'pages'), { recursive: true })
  const context = await browser.newContext({ viewport: { width: 1500, height: 1800 }, deviceScaleFactor: SCALE, acceptDownloads: true })
  const status = { file: basename(file), product: 'univer' }
  try {
    const page = await context.newPage()
    const analyser = await context.newPage()
    await page.bringToFront()
    await page.goto(URL, { waitUntil: 'networkidle', timeout: 90000 })
    const started = Date.now()
    await page.locator('input[type=file]').first().setInputFiles(file)
    await page.getByText('Import complete').waitFor({ timeout: 300000 })
    status.openSeconds = Math.round((Date.now() - started) / 100) / 10
    await page.getByRole('button', { name: 'Dismiss message' }).click().catch(() => {})
    const { total, label } = await totalPages(page)
    // Walk down the document: capture the first complete page, then scroll it just past the canvas top so the
    // next page is the first complete one in the following screenshot.
    const rect = await page.evaluate(() => {
      const c = [...document.querySelectorAll('canvas')].map(e => e.getBoundingClientRect()).sort((a, b) => b.width * b.height - a.width * a.height)[0]
      return { top: c.top, bottom: c.bottom, left: c.left, x: c.left + c.width / 2, y: c.top + c.height / 2 }
    })
    const area = { top: Math.round(rect.top * SCALE), bottom: Math.round(rect.bottom * SCALE), left: Math.round(rect.left * SCALE) }
    await page.mouse.move(rect.x, rect.y)
    let captured = 0, guard = 0, previous = null, first = null, waits = 0
    while (captured < total && guard++ < total * 6 + 10) {
      await page.waitForTimeout(900)
      const shot = await page.screenshot()
      const boxes = await findPages(analyser, shot, Math.round(rect.x * SCALE), area)
      if (!boxes.length) { await page.mouse.wheel(0, 250); continue }
      const box = boxes[0]
      // Unpainted canvas has the background colour too, so a page still being painted looks cut short.
      // Even a landscape page is at least 0.6 of its width tall; wait for the paint before taking it.
      if (box.bottom - box.top < (box.right - box.left) * 0.6 && waits++ < 4) { await page.waitForTimeout(1500); continue }
      waits = 0
      const clip = { x: box.left / SCALE, y: box.top / SCALE, width: (box.right - box.left) / SCALE, height: (box.bottom - box.top) / SCALE }
      const image = await page.screenshot({ clip })
      // The end of the document is reached when scrolling no longer brings a new page.
      if (previous && image.equals(previous)) break
      previous = image
      first ??= clip
      await writeFile(join(dest, 'pages', `p${String(++captured).padStart(2, '0')}.png`), image)
      await page.mouse.wheel(0, (box.bottom - area.top) / SCALE + 4)
    }
    status.pagesReported = total
    status.pageLabel = label
    await download(page, join(dest, 'export.docx'))
    // Local edit: back at the top, click past the end of the first page's heading line and type the marker.
    // The heading is the first non-empty paragraph of every probe and composite document.
    await page.mouse.move(first?.x ?? 750, (first?.y ?? 600) + 200)
    for (let i = 0; i < total * 3 + 10; i++) {
      await page.mouse.wheel(0, -1200)
      await page.waitForTimeout(150)
      if ((await totalPages(page)).label.startsWith('Page 1 of')) break
    }
    for (let i = 0; i < 5; i++) { await page.mouse.wheel(0, -1200); await page.waitForTimeout(150) }
    await page.waitForTimeout(1200)
    if (first) {
      await page.mouse.click(first.x + first.width * 0.86, first.y + first.height * 0.094)
      await page.keyboard.press('End')
      await page.keyboard.insertText('【已编辑】')
      await page.waitForTimeout(800)
      if (process.env.DEBUG) await page.screenshot({ path: join(dest, 'edit-debug.png') })
      await download(page, join(dest, 'export-edited.docx'))
      status.edited = 'ok'
    } else status.edited = 'no-page'
    Object.assign(status, { status: captured === total ? 'ok' : 'partial', pages: captured })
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
