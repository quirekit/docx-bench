// Render documents in the ONLYOFFICE Docs web editor, the same editor users open in a browser.
// node tools/render/onlyoffice-web.mjs <quirekit-repo> <out-dir> <file.docx>...
// Needs the local Document Server container (docker name bench-onlyoffice, port 8095) with bench.html under
// web-apps, and the file server on 8770 serving <BENCH_SERVE>/files to the container as host.docker.internal.
// Pages are shown one at a time at fit-to-page zoom and cropped from the white page on the grey workspace.
// Exports go through the editor's own Download as DOCX, so they are what a user saves.
import { createRequire } from 'node:module'
import { copyFile, mkdir, writeFile } from 'node:fs/promises'
import { basename, join, resolve } from 'node:path'

const [repoArg, outArg, ...files] = process.argv.slice(2)
const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
const SERVE = process.env.BENCH_SERVE || '.work/bench-serve'
const EDITOR = 'http://127.0.0.1:8095/web-apps/bench.html'
const SCALE = 1.5

/**
 * Find the pages in a screenshot, top to bottom. Pages are separated by the flat grey workspace: a row is a gap
 * when every sampled pixel across the middle span has the workspace colour, so page content never splits a page.
 * @param {import('@playwright/test').Page} analyser Blank helper page.
 * @param {Buffer} png Screenshot of the editor view.
 * @returns {Promise<{left: number, top: number, right: number, bottom: number, complete: boolean}[]>} Device-pixel boxes;
 * complete is false for a page cut by the top or bottom of the view.
 */
async function pageBox(analyser, png) {
  return analyser.evaluate(async data => {
    const img = new Image(); img.src = 'data:image/png;base64,' + data; await img.decode()
    const c = document.createElement('canvas'); c.width = img.width; c.height = img.height
    const ctx = c.getContext('2d'); ctx.drawImage(img, 0, 0)
    const px = ctx.getImageData(0, 0, c.width, c.height).data
    const at = (x, y) => { const i = (y * c.width + x) * 4; return [px[i], px[i + 1], px[i + 2]] }
    const bg = at(4, 4)
    // The workspace beside a page that is narrower than the view is a lighter grey than the corner sample.
    const isBg = (x, y) => {
      const p = at(x, y)
      if (Math.abs(p[0] - bg[0]) + Math.abs(p[1] - bg[1]) + Math.abs(p[2] - bg[2]) < 6) return true
      return Math.abs(p[0] - 243) + Math.abs(p[1] - 243) + Math.abs(p[2] - 243) < 4
    }
    const cx = Math.round(c.width / 2)
    // A gap row is workspace across the whole view; a light grey fill inside a page still leaves the white margins.
    const gap = y => { for (let x = 12; x < c.width - 12; x += 3) if (!isBg(x, y)) return false; return true }
    const boxes = []
    let start = -1
    for (let y = 0; y < c.height; y++) {
      const g = gap(y)
      if (!g && start < 0) start = y
      if ((g || y === c.height - 1) && start >= 0) {
        if (y - start > 40) {
          // The page edge is the outermost non-workspace pixel of a middle row; walking out from the centre would
          // stop at the first workspace-coloured pixel inside the page, such as a full-width grey picture.
          // The median over several rows ignores workspace widgets, such as a scroll thumb, beside part of the page.
          const lefts = [], rights = []
          for (const f of [0.1, 0.3, 0.5, 0.7, 0.9]) {
            const row = Math.round(start + (y - start) * f)
            // Start inside the view edges, where a scroll track may run down the side.
            let l = 12, r = c.width - 13
            while (l < cx && isBg(l, row)) l++
            while (r > cx && isBg(r, row)) r--
            lefts.push(l); rights.push(r)
          }
          const median = v => v.sort((a, b) => a - b)[2]
          const left = median(lefts), right = median(rights)
          // Only a page with workspace above and below it is complete.
          boxes.push({ left, top: start, right: right + 1, bottom: y, complete: start > 2 && g })
        }
        start = -1
      }
    }
    return boxes
  }, png.toString('base64'))
}

/**
 * Wait for the editor to load the document and for its page count to stop changing for 4 seconds.
 * @param {import('@playwright/test').Frame} frame Editor frame.
 * @returns {Promise<number>} Page count.
 */
async function settle(frame) {
  // getCountPages throws until the document model exists.
  await frame.waitForFunction(() => { try { return window.editor.getCountPages() > 0 } catch { return false } }, null, { timeout: 300000, polling: 500 })
  return frame.evaluate(() => new Promise(done => {
    let last = -1, since = performance.now()
    const tick = () => {
      const n = window.editor.getCountPages()
      if (n !== last) { last = n; since = performance.now() }
      if (performance.now() - since > 4000) done(n); else setTimeout(tick, 250)
    }
    tick()
  }))
}

/**
 * Close the warning the editor shows because this test page has no save callback.
 * @param {import('@playwright/test').Frame} frame Editor frame.
 * @returns {Promise<void>}
 */
async function dismiss(frame) {
  for (let i = 0; i < 3; i++) {
    const ok = frame.locator('.asc-window.modal button', { hasText: /确定|OK/ }).filter({ visible: true }).first()
    if (!await ok.count()) return
    await ok.click().catch(() => {})
    await frame.waitForTimeout(300)
  }
}

/**
 * Export the document through 文件 → 下载为 → DOCX.
 * @param {import('@playwright/test').Page} page Host page.
 * @param {import('@playwright/test').Frame} frame Editor frame.
 * @param {string} target Output path.
 * @returns {Promise<void>}
 */
async function exportDocx(page, frame, target) {
  await dismiss(frame)
  await frame.locator('#file-menu-panel, .toolbar').first().waitFor({ timeout: 30000 }).catch(() => {})
  await frame.getByText('文件', { exact: true }).first().click()
  await frame.getByText('下载为', { exact: true }).filter({ visible: true }).first().click()
  const download = page.waitForEvent('download', { timeout: 300000 }).catch(async error => {
    if (process.env.DEBUG) await page.screenshot({ path: target.replace(/\.docx$/, '-timeout.png') })
    throw error
  })
  await frame.locator('button.btn-doc-format[format="65"]').filter({ visible: true }).first().click()
  // A compatibility-mode document asks to confirm saving in the new format, as a user would accept it.
  let pending = true
  download.finally(() => { pending = false }).catch(() => {})
  while (pending) {
    await dismiss(frame)
    await page.waitForTimeout(500)
  }
  const file = await download
  await file.saveAs(target)
  await page.keyboard.press('Escape')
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
  const status = { file: basename(file), product: 'onlyoffice-web' }
  // The container fetches the document from the host file server; an ASCII name avoids URL encoding issues.
  const served = `bench-${Date.now()}.docx`
  await mkdir(join(SERVE, 'files'), { recursive: true })
  await copyFile(file, join(SERVE, 'files', served))
  const context = await browser.newContext({ viewport: { width: 1500, height: 2700 }, deviceScaleFactor: SCALE, acceptDownloads: true, locale: 'zh-CN' })
  try {
    const page = await context.newPage()
    const analyser = await context.newPage()
    await page.bringToFront()
    const started = Date.now()
    await page.goto(`${EDITOR}?file=${served}&key=${served.replace('.docx', '')}`, { waitUntil: 'load', timeout: 90000 })
    const frame = await (await page.waitForSelector('iframe', { timeout: 60000 })).contentFrame()
    const total = await settle(frame)
    status.openSeconds = Math.round((Date.now() - started) / 100) / 10
    await dismiss(frame)
    const view = await frame.evaluate(() => { const r = document.getElementById('id_viewer').getBoundingClientRect(); return { x: r.x, y: r.y, width: r.width, height: r.height } })
    const offset = await page.evaluate(() => { const r = document.querySelector('iframe').getBoundingClientRect(); return { x: r.x, y: r.y } })
    const clip = { x: view.x + offset.x, y: view.y + offset.y, width: view.width, height: view.height }
    // One page at a time at 100 % zoom. goToPage puts that page's top at the top of the view and the editor ignores
    // synthetic wheel scrolling, so page i is taken as the second page shown after going to page i - 1; the view is
    // tall enough for two pages. Spelling marks are switched off because they are editor chrome, not content.
    await frame.evaluate(() => { window.editor.asc_setSpellCheck(false); window.editor.zoom(100) })
    // A protected document shows a floating "read only" notice over the gap above page 1; hide it so the gap is found.
    await frame.evaluate(() => {
      for (const el of document.querySelectorAll('body *')) {
        if (el.children.length || !/文档受到保护|protected/i.test(el.textContent)) continue
        let box = el
        while (box.parentElement && box.parentElement !== document.body && !['absolute', 'fixed'].includes(getComputedStyle(box).position)) box = box.parentElement
        box.style.display = 'none'
      }
    })
    let first = null
    for (let i = 0; i < total; i++) {
      // goToPage does not scroll some documents; the last page is reached by scrolling the view to its end.
      if (i === total - 1) await frame.evaluate(() => { window.editor.goToPage(window.editor.getCountPages() - 1); window.editor.ViewScrollToY(1e7) })
      else await frame.evaluate(n => window.editor.goToPage(n), Math.max(0, i - 1))
      await page.waitForTimeout(900)
      const shot = await page.screenshot({ clip })
      const boxes = await pageBox(analyser, shot)
      if (process.env.DEBUG) { await writeFile(join(dest, `shot-${i + 1}.png`), shot); console.error(i + 1, JSON.stringify(boxes)) }
      // At the end of the document the view cannot scroll page i - 1 to the top, so the last page is the last
      // complete page in the view rather than the second one.
      const pick = i === 0 ? boxes[0] : i === total - 1 ? boxes.filter(b => b.complete).at(-1) : boxes[1]
      const box = pick?.complete ? pick : null
      if (!box) { if (process.env.DEBUG) await writeFile(join(dest, `miss-${i + 1}.png`), shot); throw new Error(`page ${i + 1} not found in the view`) }
      const pageClip = { x: clip.x + box.left / SCALE, y: clip.y + box.top / SCALE, width: (box.right - box.left) / SCALE, height: (box.bottom - box.top) / SCALE }
      first ??= pageClip
      await page.screenshot({ path: join(dest, 'pages', `p${String(i + 1).padStart(2, '0')}.png`), clip: pageClip })
    }
    await exportDocx(page, frame, join(dest, 'export.docx'))
    // Local edit: click into the first line of page 1 (every probe and composite starts with its heading), go to
    // the line end and type the marker.
    await frame.evaluate(() => window.editor.goToPage(0))
    await page.waitForTimeout(800)
    await page.mouse.click(first.x + first.width * 0.3, first.y + first.height * 0.105)
    await page.keyboard.press('End')
    await page.keyboard.insertText('【已编辑】')
    await page.waitForTimeout(1000)
    if (process.env.DEBUG) await page.screenshot({ path: join(dest, 'edit-debug.png'), clip: first })
    await exportDocx(page, frame, join(dest, 'export-edited.docx'))
    status.edited = 'typed'
    Object.assign(status, { status: 'ok', pages: total })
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
