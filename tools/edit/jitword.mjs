// Edit-dimension test for JitWord (next.jitword.com): import each probe document, perform the catalog `op` of every
// weight-3 probe through the product UI (toolbar, popovers, dialogs, context menus, keyboard and mouse), capture
// before/after screenshots and export the edited document as DOCX. See tools/edit/PROTOCOL.zh-CN.md.
//
// node tools/edit/jitword.mjs <quirekit-repo> <results-date-dir> <file.docx>...
//
// Page scripts are used only to locate text, wait and read state; every change goes through mouse and keyboard.
// Needs the sign-in state .profiles/jitword.state.json. Each import creates a document in the account; this script
// never deletes documents. JitWord shows one continuous sheet, so "the probe's page" is the probe's section.
import { createRequire } from 'node:module'
import { mkdir } from 'node:fs/promises'
import { basename, join, resolve } from 'node:path'
import { PROBES, ANCHORS } from './jitword-probes.mjs'

const ENTRY = 'https://next.jitword.com/px-editor/entry'
const STATE = resolve(import.meta.dirname, '../../.profiles/jitword.state.json')

/**
 * Locate the n-th occurrence of text in the editor (or another root) and bring it into view.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string|{after:string,text:string}} text Text to find (may span inline nodes); `after` searches past an anchor.
 * @param {number} [n] Zero-based occurrence.
 * @param {string} [root] Root selector.
 * @returns {Promise<{x1:number,y1:number,x2:number,y2:number}|null>} Viewport points at the first and last character.
 */
export async function locate(page, text, n = 0, root = '.ProseMirror') {
  if (root === '.ProseMirror') await reveal(page, typeof text === 'object' ? text.after : text)
  for (let t = 0; t < 8; t++) {
    const r = await page.evaluate(({ text, n, root }) => {
      const el = document.querySelector(root)
      const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT)
      const nodes = []; let full = ''
      while (walker.nextNode()) { nodes.push([walker.currentNode, full.length]); full += walker.currentNode.textContent }
      let idx = -1
      if (typeof text === 'object') {
        const a = full.indexOf(text.after); if (a < 0) return null
        idx = a + text.after.length - 1; text = text.text
      }
      for (let i = 0; i <= n; i++) { idx = full.indexOf(text, idx + 1); if (idx < 0) return null }
      const at = off => { for (let i = nodes.length - 1; i >= 0; i--) if (nodes[i][1] <= off) return [nodes[i][0], off - nodes[i][1]] }
      const [sn, so] = at(idx), [en, eo] = at(idx + text.length - 1)
      const range = document.createRange(); range.setStart(sn, so); range.setEnd(en, eo + 1)
      const rs = [...range.getClientRects()].filter(r => r.width > 0)
      const a = rs[0], b = rs[rs.length - 1]
      if (!(a.top > 230 && b.bottom < innerHeight - 40)) { sn.parentElement.scrollIntoView({ block: 'center' }); return { moved: true } }
      return { x1: a.left + 0.5, y1: a.top + a.height / 2, x2: b.right - 0.5, y2: b.top + b.height / 2 }
    }, { text, n, root })
    if (!r) return null
    if (!r.moved) return r
    await page.waitForTimeout(700)
  }
  return null
}

/**
 * Scroll the editor until a text is rendered. Long documents render only the blocks near the viewport, so text
 * far from the current position is absent from the DOM until its region is scrolled to.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} text Text to bring into the DOM.
 * @returns {Promise<boolean>} Whether the text was found.
 */
export async function reveal(page, text) {
  const has = () => page.evaluate(t => document.querySelector('.ProseMirror').textContent.includes(t), text)
  if (await has()) return true
  const height = await page.evaluate(() => {
    const els = [...document.querySelectorAll('*')].filter(e => e.scrollHeight > e.clientHeight + 200 && /auto|scroll/.test(getComputedStyle(e).overflowY))
    els.sort((a, b) => b.scrollHeight - a.scrollHeight)
    els[0].dataset.benchScroll = '1'
    return els[0].scrollHeight
  })
  for (let y = 0; y < height; y += 600) {
    await page.evaluate(y => { document.querySelector('[data-bench-scroll]').scrollTop = y }, y)
    await page.waitForTimeout(250)
    if (await has()) { await page.waitForTimeout(300); return true }
  }
  return false
}

/**
 * Select text with a mouse drag from its first to its last character.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} text Text to select.
 * @param {number} [n] Zero-based occurrence.
 * @returns {Promise<string>} The selected text as the browser reports it.
 */
export async function select(page, text, n = 0) {
  const r = await locate(page, text, n)
  if (!r) throw new Error('text not found: ' + JSON.stringify(text))
  const m = page.mouse
  await m.click(r.x1 - 0.3, r.y1); await page.waitForTimeout(150)
  await m.down(); await m.move((r.x1 + r.x2) / 2, (r.y1 + r.y2) / 2, { steps: 5 }); await m.move(r.x2, r.y2, { steps: 5 }); await m.up()
  await page.waitForTimeout(250)
  return page.evaluate(() => getSelection().toString())
}

/**
 * Put the caret at the end (or start) of a text occurrence with a mouse click.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} text Anchor text.
 * @param {number} [n] Zero-based occurrence.
 * @param {boolean} [atEnd] Click after the last character instead of before the first.
 * @returns {Promise<void>}
 */
export async function caret(page, text, n = 0, atEnd = true) {
  const r = await locate(page, text, n)
  if (!r) throw new Error('text not found: ' + JSON.stringify(text))
  if (atEnd) await page.mouse.click(r.x2, r.y2); else await page.mouse.click(r.x1 - 0.3, r.y1)
  await page.waitForTimeout(200)
}

/**
 * Switch the ribbon tab.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} name Tab label, e.g. 开始.
 * @returns {Promise<void>}
 */
export async function tab(page, name) {
  await page.locator('.px-editor-toolbar-tab', { hasText: name }).first().click()
  await page.waitForTimeout(400)
}

/**
 * Click a ribbon control by its visible label.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} label Visible label.
 * @param {boolean} [exact] Match the label exactly.
 * @returns {Promise<void>}
 */
export async function tool(page, label, exact = true) {
  await page.locator('.px-editor-categorized-toolbar').getByText(label, { exact }).filter({ visible: true }).first().click()
  await page.waitForTimeout(500)
}

/**
 * Click an entry inside the visible popover (tippy) or menu.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} label Entry text.
 * @param {boolean} [exact] Match exactly.
 * @returns {Promise<void>}
 */
export async function pick(page, label, exact = true) {
  await page.locator('.tippy-content, [role=menu], [role=listbox], .el-popper, .el-dropdown-menu, [class*=context-menu], [class*=dropdown]').filter({ visible: true }).getByText(label, { exact }).filter({ visible: true }).last().click()
  await page.waitForTimeout(500)
}

/**
 * Open the dropdown arrow that sits right of a ribbon control (underline, font size, colours, line spacing...).
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} label Visible label of the control.
 * @returns {Promise<void>}
 */
export async function arrow(page, label) {
  const button = page.locator('.px-editor-categorized-toolbar .px-editor-button').filter({ hasText: label }).filter({ visible: true }).first()
  await button.scrollIntoViewIfNeeded()
  const box = await button.boundingBox()
  const pt = await page.evaluate(({ x, y, w, h }) => {
    // The arrow is either inside the trigger (chevron at its right edge) or a separate narrow button next to it.
    const next = [...document.querySelectorAll('.px-editor-categorized-toolbar .px-editor-button')].find(b => { const r = b.getBoundingClientRect(); return r.width > 0 && r.width < 24 && Math.abs(r.top - y) < 6 && r.left >= x + w - 4 && r.left < x + w + 14 })
    if (next) { const r = next.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 } }
    return { x: x + w - 5, y: y + h - 10 }
  }, { x: box.x, y: box.y, w: box.width, h: box.height })
  await page.mouse.click(pt.x, pt.y)
  await page.waitForTimeout(600)
}

/**
 * Type a colour into the #RRGGBB box of the open colour popover.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} hex Colour such as #00B050.
 * @returns {Promise<void>}
 */
export async function hexColor(page, hex) {
  const input = page.locator('.tippy-content input[placeholder="#RRGGBB"]').filter({ visible: true }).last()
  await input.click()
  await input.press('ControlOrMeta+a')
  await input.pressSequentially(hex, { delay: 30 })
  await input.press('Enter')
  await page.waitForTimeout(600)
}

/**
 * Click a colour swatch in the open colour popover. Typing into its #RRGGBB box and pressing Enter clears the
 * background colour instead of applying it, so background colours are always picked from the swatches.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} rgb Swatch colour as the page writes it, e.g. "rgb(81, 207, 102)".
 * @returns {Promise<void>}
 */
export async function swatch(page, rgb) {
  await page.locator(`.tippy-content [class*=color-picker__][style*="${rgb}"]`).filter({ visible: true }).last().click()
  await page.waitForTimeout(600)
}

/**
 * Text of the visible popovers, for checking which choices a control offers.
 * @param {import('@playwright/test').Page} page Editor page.
 * @returns {Promise<string>} Popover text.
 */
export function popText(page) {
  return page.evaluate(() => [...document.querySelectorAll('.tippy-content')].filter(e => e.offsetParent).map(e => e.innerText.replace(/\s+/g, ' ')).join(' | '))
}

/**
 * Save a viewport screenshot that shows the probe region and the ribbon.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} dir Output directory.
 * @param {string} probe Probe id.
 * @param {'before'|'after'} phase Phase.
 * @param {string} [anchor] Text to bring into view first (defaults to the probe heading).
 * @returns {Promise<void>}
 */
export async function shot(page, dir, probe, phase, anchor) {
  // Click the grey desk left of the sheet so popovers close and the selection tint does not hide the result.
  await page.keyboard.press('Escape')
  await page.mouse.click(120, 700)
  if (anchor !== null) await locate(page, anchor ?? probe)
  await page.waitForTimeout(400)
  await page.screenshot({ path: join(dir, `${probe}-${phase}.png`) })
}

/**
 * Save the document and export it as Word through the 导出 tab.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} target Output path.
 * @returns {Promise<void>}
 */
export async function exportWord(page, target) {
  await page.keyboard.press('Escape')
  await page.mouse.click(120, 700)
  // Export reads the saved document, so save through the chrome save button and wait for the saved badge.
  await page.locator('.px-chrome-save').click()
  await page.getByText('已保存').first().waitFor({ timeout: 60000 }).catch(() => {})
  await page.waitForTimeout(3000)
  await tab(page, '导出')
  const [file] = await Promise.all([page.waitForEvent('download', { timeout: 180000 }), page.locator('.px-editor-categorized-toolbar').getByText('Word', { exact: true }).first().click()])
  await file.saveAs(target)
  await tab(page, '开始')
}

/**
 * Import a probe document from the document centre; the editor opens in a new tab.
 * @param {import('@playwright/test').BrowserContext} context Signed-in context.
 * @param {string} file DOCX path.
 * @returns {Promise<import('@playwright/test').Page>} Editor page.
 */
export async function importDoc(context, file) {
  const entry = await context.newPage()
  await entry.goto(ENTRY, { waitUntil: 'networkidle', timeout: 90000 })
  if (!await entry.locator('input[type=file]').count()) throw new Error('signed out')
  const [page] = await Promise.all([context.waitForEvent('page', { timeout: 120000 }), entry.locator('input[type=file]').first().setInputFiles(file)])
  await entry.close()
  await page.waitForLoadState('networkidle', { timeout: 120000 }).catch(() => {})
  await page.locator('.word-view-page').first().waitFor({ timeout: 120000 })
  await page.waitForTimeout(6000)
  return page
}

/**
 * Run every weight-3 probe of one document, then export it.
 * @param {import('@playwright/test').Page} page Editor page with the document open.
 * @param {string} stem Document file stem, e.g. C01-字符格式.
 * @param {string} outDir results/<date>/jitword/<stem>/edit.
 * @param {string[]} [only] Probe ids to run (default all of this document).
 * @returns {Promise<Record<string,string>>} Per-probe notes from the steps (outcome text, or the error).
 */
export async function runDoc(page, stem, outDir, only) {
  await mkdir(outDir, { recursive: true })
  const notes = {}
  for (const [id, fn] of Object.entries(PROBES)) {
    if (!id.startsWith(stem.slice(0, 3)) || (only && !only.includes(id))) continue
    try {
      await page.keyboard.press('Escape')
      await shot(page, outDir, id, 'before', ANCHORS[id])
      // A step that has to show a dialog as its result saves its own after-shot and returns {note, shot: true}.
      const result = await fn(page, join(outDir, `${id}-after.png`)) ?? 'done'
      notes[id] = typeof result === 'object' ? result.note : result
      await page.keyboard.press('Escape')
      if (!(typeof result === 'object' && result.shot)) await shot(page, outDir, id, 'after', ANCHORS[id])
    } catch (error) {
      notes[id] = 'error: ' + String(error.message).slice(0, 200)
      await page.screenshot({ path: join(outDir, `${id}-after.png`) }).catch(() => {})
    }
  }
  return notes
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const [repoArg, dateDir, ...files] = process.argv.slice(2)
  const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
  const browser = await chromium.launch({ headless: true })
  const context = await browser.newContext({ storageState: STATE, viewport: { width: 1600, height: 1000 }, locale: 'zh-CN', acceptDownloads: true })
  try {
    for (const file of files) {
      const stem = basename(file, '.docx'), outDir = join(resolve(dateDir), 'jitword', stem, 'edit')
      const page = await importDoc(context, resolve(file))
      const notes = await runDoc(page, stem, outDir)
      await exportWord(page, join(outDir, 'export-ops.docx')).catch(e => { notes.export = 'failed: ' + e.message })
      console.log(JSON.stringify({ stem, url: page.url(), notes }))
      await page.close()
    }
  } finally {
    await browser.close()
  }
}
