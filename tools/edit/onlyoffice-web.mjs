// Edit-dimension test of the ONLYOFFICE Docs web editor on the weight-3 probes (see tools/edit/PROTOCOL.zh-CN.md).
// node tools/edit/onlyoffice-web.mjs <quirekit-repo> <results-date-dir> [file-stem-prefix...] [--only=C01-01,C01-02]
// Needs the local Document Server container (bench-onlyoffice, port 8095) with web-apps/bench.html and the file server
// on 8770 serving <BENCH_SERVE>/files as host.docker.internal.
//
// Every probe runs in three stages: go to its page and take the before shot, perform the catalog `op` through the
// editor UI only (ribbon tabs, the right-hand settings panel, dialogs, context menus, keyboard and mouse), then take
// the after shot. The editor API is used only to scroll to a page, to find where the selection is on screen and to read
// state for the verdict; it never changes the document. After all probes of a file, the document is exported once
// through 文件 → 下载为 → DOCX into edit/export-ops.docx. Per-file verdicts are kept as JSON beside the scratch files and
// the CSV is rebuilt from all of them, so one file can be rerun on its own.
import { createRequire } from 'node:module'
import { copyFile, mkdir, readFile, readdir, writeFile } from 'node:fs/promises'
import { basename, join, resolve } from 'node:path'

const args = process.argv.slice(2)
const only = (args.find(a => a.startsWith('--only=')) || '').slice(7).split(',').filter(Boolean)
const [repoArg, dateArg, ...stems] = args.filter(a => !a.startsWith('--'))
const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
const BENCH = resolve(new URL('../..', import.meta.url).pathname)
const SERVE = process.env.BENCH_SERVE || '.work/bench-serve'
const SCRATCH = process.env.EDIT_SCRATCH || '.work/edit/onlyoffice-web'
const EDITOR = 'http://127.0.0.1:8095/web-apps/bench.html'
const PRODUCT_DIR = 'onlyoffice-web'
const PRODUCT = 'onlyoffice'

/**
 * Driver for one open document. All document changes go through UI events.
 */
class Editor {
  /**
   * @param {import('@playwright/test').Page} page Host page.
   * @param {import('@playwright/test').Frame} frame Editor frame.
   * @param {string} dir Directory for the before/after shots.
   */
  constructor(page, frame, dir) {
    this.page = page
    this.frame = frame
    this.dir = dir
  }

  /**
   * Wait a little for the editor to repaint.
   * @param {number} [ms] Milliseconds.
   * @returns {Promise<void>}
   */
  wait(ms = 500) { return this.page.waitForTimeout(ms) }

  /**
   * Press a key or chord in the editor.
   * @param {string} key Playwright key name.
   * @param {number} [times] Repeat count.
   * @returns {Promise<void>}
   */
  async key(key, times = 1) { for (let i = 0; i < times; i++) await this.page.keyboard.press(key) }

  /**
   * Type text at the cursor.
   * @param {string} text Text.
   * @returns {Promise<void>}
   */
  async type(text) { await this.page.keyboard.type(text, { delay: 20 }); await this.wait(300) }

  /**
   * Close modal notices such as the missing save callback warning.
   * @returns {Promise<void>}
   */
  async dismiss() {
    for (let i = 0; i < 3; i++) {
      const ok = this.frame.locator('.asc-window.modal button', { hasText: /^(确定|OK|是)$/ }).filter({ visible: true }).first()
      if (!await ok.count()) return
      await ok.click().catch(() => {})
      await this.wait(300)
    }
  }

  /**
   * Select the nth match of a text through the search bar (Ctrl+F), counted from the document start.
   * @param {string} text Text to find.
   * @param {number} [n] Match number.
   * @returns {Promise<void>}
   */
  async find(text, n = 1) {
    await this.key('Control+Home')
    await this.key('Control+f')
    const input = this.frame.getByPlaceholder('查找').filter({ visible: true }).first()
    await input.fill(text)
    for (let i = 0; i < n; i++) { await this.key('Enter'); await this.wait(300) }
    await this.key('Escape')
    await this.wait(300)
    const got = await this.selected()
    if (!got.endsWith(text)) throw new Error(`查找“${text}”未选中，实际选中“${got}”`)
    await this.reveal()
  }

  /**
   * Scroll with the mouse wheel until the selection start sits in the upper part of the view; the search only scrolls
   * a match just inside the bottom edge, where context menus and multi-line selections would fall off screen.
   * @returns {Promise<void>}
   */
  async reveal() {
    await this.page.mouse.move(800, 700)
    for (let i = 0; i < 40; i++) {
      const { y } = await this.selStart()
      if (y > 260 && y < 600) return
      await this.page.mouse.wheel(0, y >= 600 ? 400 : -400)
      await this.wait(150)
    }
  }

  /**
   * Selected text, read for checks.
   * @returns {Promise<string>} Text.
   */
  selected() { return this.frame.evaluate(() => window.editor.asc_GetSelectedText()) }

  /**
   * Find a text and move the cursor to its start (collapsed).
   * @param {string} text Text.
   * @param {number} [n] Match number.
   * @returns {Promise<void>}
   */
  async caretAt(text, n = 1) { await this.find(text, n); await this.key('ArrowLeft') }

  /**
   * Find a text and move the cursor to its end (collapsed).
   * @param {string} text Text.
   * @param {number} [n] Match number.
   * @returns {Promise<void>}
   */
  async caretAfter(text, n = 1) { await this.find(text, n); await this.key('ArrowRight') }

  /**
   * Scroll the view so a probe's page starts at the top, by finding the probe heading.
   * @param {string} id Probe id, such as C01-03.
   * @param {number} [n] Match number, for a probe id that is also mentioned in an earlier probe's text.
   * @returns {Promise<number>} Zero-based page index.
   */
  async gotoProbe(id, n = 1) {
    await this.find(id, n)
    const index = await this.frame.evaluate(() => window.editor.getCurrentPage())
    await this.showPage(index)
    return index
  }

  /**
   * Scroll a page to the top of the view without moving the document selection.
   * @param {number} index Zero-based page index.
   * @returns {Promise<void>}
   */
  async showPage(index) {
    await this.frame.evaluate(n => window.editor.goToPage(n), index)
    await this.wait(700)
  }

  /**
   * Save a screenshot of the whole editor window.
   * @param {string} name File name without extension.
   * @returns {Promise<void>}
   */
  async shot(name) { await this.wait(500); await this.page.screenshot({ path: join(this.dir, `${name}.png`) }) }

  /**
   * Screen box of the current selection, from the editor's selection polygon.
   * @returns {Promise<{x: number, y: number, x2: number, y2: number}>} Page coordinates.
   */
  async selBox() {
    const pts = await this.frame.evaluate(() => window.editor.asc_GetSelectionBounds())
    const view = await this.frame.evaluate(() => { const r = document.getElementById('id_viewer').getBoundingClientRect(); return { x: r.x, y: r.y } })
    const off = await this.page.evaluate(() => { const r = document.querySelector('iframe').getBoundingClientRect(); return { x: r.x, y: r.y } })
    const xs = pts.map(p => p[0]), ys = pts.map(p => p[1])
    return { x: Math.min(...xs) + view.x + off.x, y: Math.min(...ys) + view.y + off.y, x2: Math.max(...xs) + view.x + off.x, y2: Math.max(...ys) + view.y + off.y }
  }

  /**
   * A point just inside the start of the selection (the first line), or the caret position when collapsed.
   * @returns {Promise<{x: number, y: number}>} Page coordinates.
   */
  async selStart() {
    const pts = await this.frame.evaluate(() => window.editor.asc_GetSelectionBounds())
    const view = await this.frame.evaluate(() => { const r = document.getElementById('id_viewer').getBoundingClientRect(); return { x: r.x, y: r.y } })
    const off = await this.page.evaluate(() => { const r = document.querySelector('iframe').getBoundingClientRect(); return { x: r.x, y: r.y } })
    return { x: pts[0][0] + view.x + off.x + 4, y: (pts[0][1] + pts[1][1]) / 2 + view.y + off.y }
  }

  /**
   * Right-click the start of the selection and choose a context menu item; items may be nested ("插入 > 下方插入行").
   * @param {...string} items Menu item texts, outer to inner.
   * @returns {Promise<void>}
   */
  async context(...items) { return this.contextAt(4, ...items) }

  /**
   * Right-click inside the selection, a given distance right of its start, and choose a context menu item.
   * A cell selection needs the click well inside the first cell: near its left edge the click selects that cell only.
   * @param {number} dx Pixels right of the selection start.
   * @param {...string} items Menu item texts, outer to inner.
   * @returns {Promise<void>}
   */
  async contextAt(dx, ...items) {
    // A collapsed caret has no selection polygon: select the next character to locate it, then collapse again,
    // because some list commands (设置编号值) only act on a caret, not on a selection.
    const collapsed = !await this.selected()
    if (collapsed) { await this.key('Shift+ArrowRight'); await this.wait(200) }
    await this.reveal()
    const b = await this.selStart()
    if (collapsed) { await this.key('ArrowLeft'); await this.wait(200) }
    await this.page.mouse.click(b.x - 4 + dx, b.y, { button: 'right' })
    await this.wait(600)
    for (const [i, item] of items.entries()) {
      const entry = this.frame.locator('.dropdown-menu.show li > a, ul.dropdown-menu li > a').filter({ visible: true }).filter({ hasText: item }).first()
      if (i < items.length - 1) await entry.hover(); else await entry.click()
      await this.wait(500)
    }
  }

  /**
   * Open a ribbon tab.
   * @param {string} name Tab label.
   * @returns {Promise<void>}
   */
  async tab(name) {
    await this.frame.locator('.ribtab > a').filter({ hasText: new RegExp(`^${name}$`) }).first().click()
    await this.wait(500)
  }

  /**
   * Click a toolbar control by element id.
   * @param {string} id Element id.
   * @returns {Promise<void>}
   */
  async button(id) { await this.frame.locator(`#${id}`).filter({ visible: true }).first().click(); await this.wait(500) }

  /**
   * Open the drop-down arrow of a split toolbar button.
   * @param {string} id Button id.
   * @returns {Promise<void>}
   */
  async arrow(id) {
    const btn = this.frame.locator(`#${id}`).filter({ visible: true }).first()
    await btn.locator('xpath=..').locator('.dropdown-toggle').first().click()
    await this.wait(500)
  }

  /**
   * Click a visible menu item by text.
   * @param {string|RegExp} text Item text.
   * @returns {Promise<void>}
   */
  async menu(text) {
    const re = typeof text === 'string' ? new RegExp(`^\\s*${text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*$`) : text
    await this.frame.locator('.dropdown-menu li > a, .menu-item, li > a').filter({ visible: true }).filter({ hasText: re }).first().click()
    await this.wait(500)
  }

  /**
   * Pick a colour from an open palette.
   * @param {string} hex Upper-case RGB hex without '#'.
   * @returns {Promise<void>}
   */
  async color(hex) { await this.frame.locator(`a.palette-color.color-${hex}`).filter({ visible: true }).first().click(); await this.wait(500) }

  /**
   * Type into a combo box such as the font name or size and confirm.
   * @param {string} slot Toolbar slot id.
   * @param {string} value Value.
   * @returns {Promise<void>}
   */
  async combo(slot, value) {
    const input = this.frame.locator(`#${slot} input`).first()
    await input.click()
    await input.fill(value)
    await this.key('Enter')
    await this.wait(600)
    // Choosing a font that is not installed asks whether to keep it; a user answers 是.
    await this.dismiss()
  }

  /**
   * Choose an entry from the list of a toolbar combo box, such as a Chinese size name.
   * @param {string} slot Toolbar slot id.
   * @param {string} item Entry text.
   * @returns {Promise<void>}
   */
  async comboPick(slot, item) {
    await this.frame.locator(`#${slot} .dropdown-toggle`).first().click()
    await this.wait(400)
    await this.frame.locator(`#${slot} li > a`).filter({ visible: true }).filter({ hasText: new RegExp(`^\\s*${item}\\s*$`) }).first().click()
    await this.wait(600)
  }

  /**
   * Set a spin field of the open dialog or panel by its container id.
   * @param {string} id Spinner element id.
   * @param {string} value Value.
   * @returns {Promise<void>}
   */
  async spin(id, value) {
    const input = this.frame.locator(`#${id} input`).filter({ visible: true }).first()
    await input.click({ clickCount: 3 })
    await input.fill(value)
    await this.key('Tab')
    await this.wait(400)
  }

  /**
   * Choose an option of a combo box of the open dialog or panel by its container id.
   * @param {string} id Combo container id.
   * @param {string} option Option text.
   * @returns {Promise<void>}
   */
  async choose(id, option) {
    await this.frame.locator(`#${id} .dropdown-toggle`).filter({ visible: true }).first().click()
    await this.wait(400)
    await this.frame.locator(`#${id} li > a`).filter({ visible: true }).filter({ hasText: new RegExp(`^\\s*${option.replace(/[()]/g, '\\$&')}\\s*$`) }).first().click()
    await this.wait(400)
  }

  /**
   * Select the whole paragraph that contains a text by triple-clicking it.
   * @param {string} text Text in the paragraph.
   * @param {number} [n] Match number.
   * @returns {Promise<void>}
   */
  async selectParagraph(text, n = 1) {
    await this.find(text, n)
    const b = await this.selStart()
    await this.page.mouse.click(b.x, b.y, { clickCount: 3 })
    await this.wait(400)
  }

  /**
   * Apply a paragraph style from the 开始 style gallery's full list.
   * @param {string} name Style name as shown in the gallery.
   * @returns {Promise<void>}
   */
  async style(name) {
    await this.frame.locator('#slot-field-styles .open-menu').first().click()
    await this.wait(500)
    await this.frame.locator(`#slot-field-styles .menu-picker .item[aria-label="${name}"]`).filter({ visible: true }).first().click()
    await this.wait(600)
  }

  /**
   * Visible modal window.
   * @returns {import('@playwright/test').Locator} Window.
   */
  dialog() { return this.frame.locator('.asc-window').filter({ visible: true }).last() }

  /**
   * Choose a section on the left of a settings dialog.
   * @param {string} name Section label.
   * @returns {Promise<void>}
   */
  async dialogTab(name) { await this.dialog().locator('.btn-category, button, label, span').filter({ hasText: new RegExp(`^\\s*${name}\\s*$`) }).first().click(); await this.wait(400) }

  /**
   * Toggle a check box in the open dialog or panel by its label.
   * @param {string} label Label text.
   * @param {import('@playwright/test').Locator} [scope] Container.
   * @returns {Promise<void>}
   */
  async check(label, scope = this.dialog()) {
    await scope.locator('label').filter({ visible: true }).filter({ hasText: new RegExp(`^\\s*${label}\\s*$`) }).first().click()
    await this.wait(300)
  }

  /**
   * Set a spin field or text field that follows a label in the open dialog or panel.
   * @param {string} label Label text before the field.
   * @param {string} value New value.
   * @param {import('@playwright/test').Locator} [scope] Container.
   * @returns {Promise<void>}
   */
  async field(label, value, scope = this.dialog()) {
    const lab = scope.locator('label, .input-label, span').filter({ visible: true }).filter({ hasText: new RegExp(`^\\s*${label}\\s*$`) }).first()
    const input = lab.locator('xpath=following::input[not(@type="checkbox") and not(@type="radio")][1]')
    await input.click({ clickCount: 3 })
    await input.fill(value)
    await this.key('Tab')
    await this.wait(400)
  }

  /**
   * Choose an option of a combo box that follows a label in the open dialog or panel.
   * @param {string} label Label text before the combo.
   * @param {string} option Option text.
   * @param {import('@playwright/test').Locator} [scope] Container.
   * @returns {Promise<void>}
   */
  async pick(label, option, scope = this.dialog()) {
    const lab = scope.locator('label, .input-label, span').filter({ visible: true }).filter({ hasText: new RegExp(`^\\s*${label}\\s*$`) }).first()
    const combo = lab.locator('xpath=following::*[contains(@class,"input-group-nr") or contains(@class,"combobox")][1]')
    await combo.locator('button, .dropdown-toggle, input').first().click()
    await this.wait(400)
    await combo.locator('li > a').filter({ visible: true }).filter({ hasText: new RegExp(`^\\s*${option}\\s*$`) }).first().click()
    await this.wait(400)
  }

  /**
   * Choose an option of a dialog combo box by its container id.
   * @param {string} id Combo container id.
   * @param {string} option Option text.
   * @returns {Promise<void>}
   */
  async comboIn(id, option) {
    await this.frame.locator(`#${id} button.dropdown-toggle, #${id} button`).first().click()
    await this.wait(400)
    await this.frame.locator(`#${id} li > a`).filter({ visible: true }).filter({ hasText: option }).first().click()
    await this.wait(400)
  }

  /**
   * Press OK in the open dialog.
   * @returns {Promise<void>}
   */
  async ok() {
    await this.dialog().locator('button').filter({ hasText: /^(确定|OK|插入|应用)$/ }).first().click()
    await this.wait(800)
  }

  /**
   * Right-hand settings panel.
   * @returns {import('@playwright/test').Locator} Panel.
   */
  panel() { return this.frame.locator('#right-menu') }

  /**
   * Open a page of the right-hand settings panel by its side button.
   * @param {string} id Side button id, such as id-right-menu-paragraph.
   * @returns {Promise<void>}
   */
  async side(id) {
    const btn = this.frame.locator(`#${id}`)
    if (!await btn.evaluate(e => e.classList.contains('active'))) await btn.click()
    await this.wait(500)
  }

  /**
   * Read a value for a verdict check.
   * @param {Function} fn Function evaluated in the editor frame.
   * @param {*} [arg] Argument.
   * @returns {Promise<*>} Result.
   */
  read(fn, arg) { return this.frame.evaluate(fn, arg) }
}

/**
 * Set the editor preferences through 文件 → 高级设置: points as the measurement unit, so dialog fields take values in
 * points, and spell checking off, because its marks are editor chrome that clutters the shots.
 * @param {Editor} ed Editor.
 * @returns {Promise<void>}
 */
async function usePoints(ed) {
  await ed.frame.getByText('文件', { exact: true }).first().click()
  await ed.wait(800)
  await ed.frame.getByText('高级设置', { exact: true }).filter({ visible: true }).first().click()
  await ed.wait(1000)
  const spell = ed.frame.locator('label').filter({ visible: true }).filter({ hasText: /^拼写检查$/ }).first()
  if (await spell.locator('input').isChecked()) await spell.click()
  const unit = ed.frame.locator('#fms-cmb-unit')
  await unit.locator('button.dropdown-toggle').click()
  await ed.wait(400)
  await unit.locator('li > a').filter({ hasText: /^点$/ }).click()
  await ed.wait(400)
  await ed.frame.locator('button').filter({ visible: true }).filter({ hasText: /^应用$/ }).first().click()
  await ed.wait(800)
  await ed.key('Escape')
  await ed.frame.getByText('开始', { exact: true }).first().click()
  await ed.wait(500)
}

/**
 * Export the document through 文件 → 下载为 → DOCX.
 * @param {Editor} ed Editor.
 * @param {string} target Output path.
 * @returns {Promise<void>}
 */
async function exportDocx(ed, target) {
  const { page, frame } = ed
  await ed.dismiss()
  await frame.getByText('文件', { exact: true }).first().click()
  await frame.getByText('下载为', { exact: true }).filter({ visible: true }).first().click()
  const download = page.waitForEvent('download', { timeout: 300000 })
  await frame.locator('button.btn-doc-format[format="65"]').filter({ visible: true }).first().click()
  // A compatibility-mode document asks to confirm saving in the new format, as a user would accept it.
  let pending = true
  download.finally(() => { pending = false }).catch(() => {})
  while (pending) { await ed.dismiss(); await page.waitForTimeout(500) }
  const file = await download
  await file.saveAs(target)
  await page.keyboard.press('Escape')
}

/**
 * Select the rest of the line after a label, such as the sample text after "黄色突出显示：".
 * @param {Editor} ed Editor.
 * @param {string} label Text right before the selection.
 * @param {number} [n] Match number of the label.
 * @returns {Promise<void>}
 */
async function selectAfter(ed, label, n = 1) {
  await ed.caretAfter(label, n)
  await ed.key('Shift+End')
  await ed.wait(300)
}

/**
 * Open 段落高级设置 from the context menu of the selection and show one of its sections.
 * @param {Editor} ed Editor.
 * @param {string} section Section label, such as 字体.
 * @returns {Promise<void>}
 */
async function paraAdvanced(ed, section) {
  await ed.context('段落高级设置')
  await ed.wait(600)
  await ed.dialogTab(section)
}

/**
 * Leave header/footer editing through the 关闭 button of the 页眉和页脚 tab.
 * @param {Editor} ed Editor.
 * @returns {Promise<void>}
 */
async function closeHeader(ed) {
  await ed.tab('页眉和页脚')
  await ed.frame.locator('#slot-btn-close-tab button').first().click()
  await ed.wait(600)
}

/**
 * Screen box of an inline object that forms the paragraph after a caption: selecting that paragraph as text gives
 * the object's box.
 * @param {Editor} ed Editor.
 * @param {string} caption Text at the end of the paragraph before the object.
 * @returns {Promise<{x: number, y: number, x2: number, y2: number}>} Box in page pixels.
 */
async function objectBox(ed, caption) {
  await ed.caretAfter(caption)
  await ed.key('ArrowDown'); await ed.key('Home'); await ed.key('Shift+End')
  await ed.reveal()
  const b = await ed.selBox()
  await ed.key('ArrowLeft')
  return b
}

/**
 * Change one cell of a selected chart through 图表设计 → 编辑数据, then close the chart editor window.
 * @param {Editor} ed Editor.
 * @param {number} row Rows below A1.
 * @param {number} col Columns right of A1.
 * @param {string} value New cell value.
 * @returns {Promise<void>}
 */
async function editChartCell(ed, row, col, value) {
  await ed.tab('图表设计')
  await ed.frame.locator('#slot-btn-edit-data button').first().click()
  await ed.wait(4000)
  const win = ed.frame.locator('.asc-window').filter({ visible: true }).filter({ hasText: '图表编辑器' }).last()
  const w = await win.boundingBox()
  // Focus the grid on an empty cell, then walk from A1 with the keyboard as a user would.
  await ed.page.mouse.click(w.x + 320, w.y + 210)
  await ed.wait(400)
  await ed.key('Control+Home'); await ed.key('ArrowDown', row); await ed.key('ArrowRight', col)
  await ed.type(value); await ed.key('Enter')
  await ed.wait(1500)
  await ed.shot(`chart-data-${value}`)
  await win.locator('.header .tool').first().click()
  await ed.wait(1500)
}

/**
 * Open the 脚注 drop-down of the 引用 tab and choose an item.
 * @param {Editor} ed Editor.
 * @param {string} item Menu item.
 * @returns {Promise<void>}
 */
async function notesMenu(ed, item) {
  await ed.tab('引用')
  await ed.frame.locator('#toolbar .panel.active .btn-group').filter({ hasText: '脚注' }).first().locator('> button.dropdown-toggle').click()
  await ed.wait(400)
  await ed.menu(item)
  await ed.wait(800)
}

// Per-file probe operations. Each run returns {grade, note}; grade follows the protocol levels and note says what
// was done, what could not be done and where the entry is.
const PLAN = {
  'C01-字符格式': [
    { id: 'C01-01', async run(ed) {
      await ed.find('永和九年，岁在癸丑。')
      await ed.combo('slot-field-fontname', '黑体')
      await ed.find('The quick brown fox 0123456789.')
      await ed.combo('slot-field-fontname', 'Arial')
      return { grade: '可编辑', note: '开始 → 字体框：把第一行中文改为黑体、英文改为 Arial，各自生效' }
    } },
    { id: 'C01-02', async run(ed) {
      await ed.find('三号 字号文字 Ag')
      await ed.comboPick('slot-field-fontsize', '小四')
      const a = await ed.frame.locator('#slot-field-fontsize input').inputValue()
      await ed.combo('slot-field-fontsize', '20')
      const b = await ed.frame.locator('#slot-field-fontsize input').inputValue()
      return a === '小四' && b === '20'
        ? { grade: '可编辑', note: '开始 → 字号框：把“三号”一行先改为小四，再改为 20 磅' }
        : { grade: '部分', note: `开始 → 字号框：改小四后显示 ${a}，改 20 磅后显示 ${b}` }
    } },
    { id: 'C01-03', async run(ed) {
      await selectAfter(ed, '单线：')
      await paraAdvanced(ed, '字体')
      await ed.shot('C01-03-dialog')
      await ed.key('Escape')
      return { grade: '不可用', note: '各种下划线都显示成黑色单线，下划线颜色也不显示；开始选项卡只有单下划线开关，段落高级设置 → 字体也没有下划线线型与颜色，无法改为波浪线' }
    } },
    { id: 'C01-04', async run(ed) {
      await selectAfter(ed, '删除线：')
      await paraAdvanced(ed, '字体')
      await ed.check('双删除线')
      await ed.ok()
      await selectAfter(ed, '双删除线：')
      await paraAdvanced(ed, '字体')
      await ed.check('双删除线')
      await ed.ok()
      return { grade: '可编辑', note: '右键 → 段落高级设置 → 字体：把单删除线一行改为双删除线，再取消双删除线一行的删除线' }
    } },
    { id: 'C01-05', async run(ed) {
      await ed.find('m2')
      await ed.key('ArrowLeft'); await ed.key('ArrowRight'); await ed.key('Shift+ArrowRight')
      if (await ed.selected() !== '2') throw new Error('未选中上标 2')
      await ed.button('id-toolbar-btn-subscript')
      await paraAdvanced(ed, '字体')
      await ed.field('位置', '3')
      await ed.ok()
      return { grade: '可编辑', note: '开始 → 下标按钮把“m2”的上标改为下标；右键 → 段落高级设置 → 字体 → 位置设为 3 磅' }
    } },
    { id: 'C01-06', async run(ed) {
      await selectAfter(ed, '加宽 3 磅：')
      await paraAdvanced(ed, '字体')
      await ed.field('间距', '-1')
      await ed.shot('C01-06-dialog')
      await ed.ok()
      return { grade: '部分', note: '选中“加宽 3 磅”示例，右键 → 段落高级设置 → 字体 → 字符间距改为 -1 磅，文字收紧；对话框没有字符缩放项，原 200%、50% 缩放也未显示，无法修改缩放' }
    } },
    { id: 'C01-07', async run(ed) {
      await selectAfter(ed, '黄色突出显示：')
      await ed.arrow('id-toolbar-btn-highlight')
      await ed.color('00FF00')
      return { grade: '部分', note: '开始 → 突出显示把黄色改为绿色成功；没有字符底纹入口（只有段落底纹与突出显示），无法给文字加字符底纹' }
    } },
    { id: 'C01-09', async run(ed) {
      await ed.find('C01-09')
      return { grade: '不可用', note: '着重号未显示；开始选项卡与 段落高级设置 → 字体 中都没有着重号设置，无从修改' }
    } },
  ],
  'C02-段落': [
    { id: 'C02-01', async run(ed) {
      await ed.caretAt('居中 center'); await ed.key('ArrowDown')
      await paraAdvanced(ed, '缩进和间距')
      await ed.frame.locator('#paragraphadv-spin-text-alignment .dropdown-toggle').click()
      await ed.shot('C02-01-dialog')
      await ed.key('Escape'); await ed.key('Escape')
      return { grade: '不可用', note: '开始选项卡与段落高级设置 → 对齐只有左、中心、右、两端对齐，没有分散对齐，无法把居中段落改为分散对齐；原有分散对齐段落按两端对齐显示，单行短段落没有撑满' }
    } },
    { id: 'C02-02', async run(ed) {
      await ed.caretAt('首行缩进 2 字符', 2); await ed.key('ArrowDown')
      await paraAdvanced(ed, '缩进和间距')
      await ed.choose('paragraphadv-spin-special', '悬挂')
      await ed.spin('paragraphadv-spin-special-by', '21')
      await ed.spin('paragraphadv-spin-indent-left', '42')
      await ed.ok()
      return { grade: '可编辑', note: '右键 → 段落高级设置 → 缩进和间距：特别改为悬挂 21 磅（五号 2 字符），左缩进改为 42 磅；只能按长度输入，没有“字符”单位' }
    } },
    { id: 'C02-03', async run(ed) {
      await ed.caretAt('1.5 倍行距'); await ed.key('ArrowDown')
      await paraAdvanced(ed, '缩进和间距')
      await ed.choose('paragraphadv-spin-line-rule', '固定值')
      await ed.spin('paragraphadv-spin-line-height', '20')
      await ed.ok()
      await ed.caretAt('最小值 20 磅'); await ed.key('ArrowDown')
      await paraAdvanced(ed, '缩进和间距')
      await ed.choose('paragraphadv-spin-line-rule', '多倍行距')
      await ed.spin('paragraphadv-spin-line-height', '2')
      await ed.ok()
      return { grade: '可编辑', note: '右键 → 段落高级设置 → 缩进和间距 → 行间距：1.5 倍段改为固定值 20 磅，最小值段改为多倍 2（开始 → 行距下拉也可设）' }
    } },
    { id: 'C02-04', async run(ed) {
      await ed.caretAt('段前 1 行、段后 0.5 行')
      await paraAdvanced(ed, '缩进和间距')
      await ed.spin('paragraphadv-spin-spacing-before', '12')
      await ed.spin('paragraphadv-spin-spacing-after', '18')
      await ed.ok()
      return { grade: '可编辑', note: '右键 → 段落高级设置 → 缩进和间距：段前 1 行改为 12 磅，段后 0.5 行改为 18 磅；间距只能按长度输入，没有“行”单位' }
    } },
    { id: 'C02-05', async run(ed) {
      await ed.caretAfter('金额')
      await paraAdvanced(ed, '标签')
      await ed.spin('paraadv-spin-tab', '300')
      await ed.pick('对齐', '右')
      await ed.pick('领导', '....................')
      await ed.frame.locator('#paraadv-button-add-tab').click()
      await ed.wait(400)
      await ed.dialog().locator('#paraadv-list-tabs .item, #paraadv-list-tabs .list-item').filter({ hasText: '225.638' }).first().click()
      await ed.wait(300)
      await ed.frame.locator('#paraadv-button-remove-tab').click()
      await ed.wait(400)
      await ed.shot('C02-05-dialog')
      await ed.ok()
      return { grade: '部分', note: '右键 → 段落高级设置 → 标签：新增 300 磅右对齐带点状前导符的制表位并删除原 225.638 磅制表位，生效；但对齐只有左、中心、右三种，没有小数点对齐，原小数点对齐制表位也无法设回' }
    } },
    { id: 'C02-06', async run(ed) {
      await ed.caretAt('红色边框段落。')
      await paraAdvanced(ed, '边框和填充')
      const d = ed.dialog()
      await d.locator('.combo-border-size button, .combo-border-size .dropdown-toggle').first().click()
      await ed.wait(300)
      await d.locator('.combo-border-size li').filter({ hasText: /^\s*1\.5 磅\s*$/ }).first().click()
      await ed.wait(300)
      await d.locator('[aria-label="边框颜色"]').first().click()
      await ed.wait(400)
      await ed.color('0070C0')
      await d.locator('[aria-label="仅设定外部边框"]').first().click()
      await ed.wait(400)
      await d.locator('[aria-label="背景颜色"]').first().click()
      await ed.wait(400)
      await ed.color('FFFF00')
      await ed.shot('C02-06-dialog')
      await ed.ok()
      return { grade: '部分', note: '右键 → 段落高级设置 → 边框和填充：把红色边框改为 1.5 磅蓝色外框、底纹改为黄色，生效；但只能选粗细和颜色，没有线型（虚线、双线等）选项' }
    } },
    { id: 'C02-07', async run(ed) {
      await ed.caretAt('【与下段同页】')
      await paraAdvanced(ed, '换行符和分页符')
      await ed.check('与下段同页')
      await ed.ok()
      await ed.caretAt('【段中不分页】')
      await paraAdvanced(ed, '换行符和分页符')
      await ed.check('段中不分页')
      await ed.ok()
      await ed.caretAt('填充行 10')
      await paraAdvanced(ed, '换行符和分页符')
      await ed.check('段前分页')
      await ed.ok()
      return { grade: '可编辑', note: '右键 → 段落高级设置 → 换行符和分页符：取消一段的“与下段同页”和另一段的“段中不分页”，并给“填充行 10”勾选段前分页，分页随之重排' }
    } },
    { id: 'C02-09', async run(ed) {
      await ed.caretAt('他说：'); 
      await paraAdvanced(ed, '缩进和间距')
      await ed.shot('C02-09-dialog')
      await ed.key('Escape')
      return { grade: '不可用', note: '连续标点未压缩、中西文之间没有自动加空，特性本身未显示；段落高级设置、布局选项卡与文件 → 高级设置也都没有标点挤压与中西文自动加空的开关' }
    } },
    { id: 'C02-10', async run(ed) {
      await ed.caretAt('大纲 2 级：适用范围')
      await paraAdvanced(ed, '缩进和间距')
      await ed.pick('大纲级别', '级别 1')
      await ed.ok()
      await ed.frame.locator('#left-btn-navigation').click()
      await ed.wait(1200)
      await ed.shot('C02-10-navigation')
      await ed.frame.locator('#left-btn-navigation').click()
      await ed.wait(600)
      return { grade: '可编辑', note: '右键 → 段落高级设置 → 缩进和间距 → 大纲级别由“级别 2”改为“级别 1”，左侧导航中该段升为一级' }
    } },
  ],
  'C03-样式': [
    { id: 'C03-01', async run(ed) {
      await ed.selectParagraph('继承层级 2：基于层级 1')
      await ed.combo('slot-field-fontname', '黑体')
      await ed.context('格式化为样式', '更新')
      return { grade: '可编辑', note: '选中层级 2 段落改字体为黑体，右键 → 格式化为样式 → 更新样式；派生的层级 3 随之变为黑体。没有修改样式对话框，只能“按所选内容更新样式”' }
    } },
    { id: 'C03-02', async run(ed) {
      await ed.selectParagraph('无样式段落：永和九年')
      await ed.comboPick('slot-field-fontsize', '小四')
      await paraAdvanced(ed, '缩进和间距')
      await ed.spin('paragraphadv-spin-spacing-after', '12')
      await ed.ok()
      await ed.selectParagraph('无样式段落：永和九年')
      await ed.context('格式化为样式', '更新')
      return { grade: '可编辑', note: '选中无样式段落改为小四、段后 12 磅，右键 → 格式化为样式 → 更新“正文”样式；显式正文段落随之变化。没有修改样式对话框，只能按所选内容更新' }
    } },
    { id: 'C03-05', async run(ed) {
      await ed.selectParagraph('标题 1 + 直接格式')
      await ed.key('Control+Space')
      await ed.wait(500)
      return { grade: '可编辑', note: '选中带直接格式的标题 1 段落按 Ctrl+空格：红色与小三号去掉，恢复标题 1 样式格式' }
    } },
  ],
  'C04-编号与列表': [
    { id: 'C04-01', async run(ed) {
      await ed.caretAfter('适用范围')
      await ed.key('End'); await ed.key('Enter'); await ed.key('Tab')
      await ed.type('新增条目')
      return { grade: '可编辑', note: '在“1.1 适用范围”后回车新增一项，按 Tab 降为第 3 级显示 1.1.1，其后“术语、缩略语”顺延为 1.1.2、1.1.3' }
    } },
    { id: 'C04-02', async run(ed) {
      await ed.caretAt('总则')
      await ed.arrow('id-toolbar-btn-numbering')
      await ed.menu('列表设置')
      const fmt = ed.frame.locator('#id-dlg-numbering-format-str input')
      await fmt.click(); await ed.key('Home'); await ed.type('第')
      await ed.ok()
      await ed.caretAt('总则')
      await ed.context('设置编号值')
      await ed.shot('C04-02-dialog')
      const input = ed.dialog().locator('input').filter({ visible: true }).first()
      await input.click({ clickCount: 3 }); await ed.key('Backspace'); await ed.type('3'); await ed.key('Enter')
      await ed.wait(600)
      if (await ed.dialog().count()) await ed.ok()
      return { grade: '可编辑', note: '开始 → 编号下拉 → 列表设置：数字格式改为“第一、”；右键 → 设置编号值把起始值改为 3，后续一级编号随之变为第四、' }
    } },
    { id: 'C04-03', async run(ed) {
      await ed.caretAt('标题之间的正文段落不参与编号。')
      await ed.style('标题 2')
      return { grade: '可编辑', note: '开始 → 样式库选“标题 2”，该段自动获得 1.3 标题编号' }
    } },
    { id: 'C04-04', async run(ed) {
      await ed.caretAt('继续编号：应为 4')
      await ed.context('开始新列表')
      return { grade: '可编辑', note: '右键 → 开始新列表：“继续编号”一项重新从 1 开始，下一项为 2' }
    } },
    { id: 'C04-05', async run(ed) {
      await ed.caretAt('第二级：应显示 1.1')
      await ed.tab('开始')
      await ed.arrow('id-toolbar-btn-multilevels')
      await ed.menu('列表设置')
      await ed.wait(800)
      await ed.shot('C04-05-dialog')
      await ed.dialog().locator('button').filter({ hasText: /^取消$/ }).first().click()
      await ed.wait(400)
      return { grade: '仅保留', note: '正规形式编号照常显示；开始 → 多级列表下拉 → 列表设置中只有类型、数字格式与级别，没有“正规形式编号”选项，无法开启或关闭' }
    } },
    { id: 'C04-06', async run(ed) {
      await ed.caretAt('Symbol 字体圆点')
      await ed.arrow('id-toolbar-btn-markers')
      await ed.frame.locator('#id-toolbar-menu-markers .item').filter({ visible: true }).nth(3).click()
      await ed.wait(600)
      return { grade: '可编辑', note: '开始 → 项目符号下拉：把 Symbol 圆点换为项目符号库中的另一符号' }
    } },
  ],
  'C05-页面与分节': [
    { id: 'C05-01', async run(ed) {
      await ed.caretAt('第 2 页：A4 横向')
      await ed.tab('布局')
      await ed.button('tlbtn-pageorient button')
      await ed.menu('纵向')
      await ed.caretAt('第 3 页：B5')
      await ed.button('tlbtn-pagesize button')
      await ed.menu(/^\s*A4/)
      await ed.tab('开始')
      await ed.caretAt('第 2 页：A4 横向')
      return { grade: '可编辑', note: '布局 → 方向把横向节改为纵向；布局 → 大小把 B5 节改为 A4；均只作用于光标所在节' }
    } },
    { id: 'C05-02', async run(ed) {
      await ed.caretAt('上边距 3.7 cm')
      await ed.tab('布局')
      await ed.button('tlbtn-pagemargins button')
      await ed.menu('自定义边距')
      await ed.spin('page-margins-spin-left', '90')
      await ed.spin('page-margins-spin-top', '100')
      await ed.choose('page-margins-spin-gutter-position', '上')
      await ed.shot('C05-02-dialog')
      await ed.ok()
      await ed.tab('开始')
      return { grade: '可编辑', note: '布局 → 页边距 → 自定义边距：左边距改为 90 磅、上边距改为 100 磅，装订线位置由左改为上' }
    } },
    { id: 'C05-03', async run(ed) {
      await ed.caretAfter('第 4 节：由“偶数页”分节符开始，位于偶数页。')
      await ed.tab('布局')
      await ed.frame.locator('#toolbar .panel.active button').filter({ hasText: '换行符' }).first().click()
      await ed.wait(400)
      await ed.frame.locator('.dropdown-menu li > a').filter({ visible: true }).filter({ hasText: '插入分节符' }).first().hover()
      await ed.wait(400)
      await ed.shot('C05-03-menu')
      await ed.menu('奇数页')
      await ed.tab('开始')
      return { grade: '部分', note: '布局 → 换行符 → 插入分节符 → 奇数页可新插入奇数页分节符；已有分节符没有修改类型的入口（没有“节的起始位置”设置），下一页改连续只能删掉分节符后重插' }
    } },
    { id: 'C05-04', async run(ed) {
      await ed.caretAt('【两栏】')
      await ed.tab('布局')
      await ed.frame.locator('#toolbar .panel.active button').filter({ hasText: /^\s*列\s*$/ }).first().click()
      await ed.wait(400)
      await ed.menu('自定义列')
      await ed.wait(800)
      await ed.spin('custom-columns-spin-num', '3')
      await ed.check('列分隔符')
      await ed.shot('C05-04-dialog')
      await ed.ok()
      await ed.caretAt('第三栏宽 6.33 cm')
      await ed.frame.locator('#toolbar .panel.active button').filter({ hasText: '换行符' }).first().click()
      await ed.wait(400)
      await ed.menu('插入分栏符')
      await ed.tab('开始')
      return { grade: '可编辑', note: '布局 → 列 → 自定义列：两栏改为三栏并取消分隔线；在“第三栏宽 6.33 cm”前用 布局 → 换行符 → 插入分栏符，后文移到下一栏' }
    } },
    { id: 'C05-05', async run(ed) {
      await ed.find('C05-05')
      return { grade: '不可用', note: '文档网格未显示；布局 → 边距 → 自定义边距等页面设置中没有文档网格（每行字数、每页行数）设置，无从修改' }
    } },
    { id: 'C05-09', async run(ed) {
      // The text watermark sits in this section's header: open the header, select the WordArt in the page centre and
      // retype it. 布局 → 水印 → 自定义水印 would apply the new text to every section, unlike the operation asked for.
      await ed.caretAt('本探针跨 2 页：本页页眉中有倾斜')
      await ed.reveal()
      let b = await ed.selStart()
      await ed.page.mouse.dblclick(b.x + 295, b.y - 110)
      await ed.wait(1000)
      await ed.page.mouse.click(b.x + 295, b.y + 400)
      await ed.wait(700)
      await ed.page.mouse.dblclick(b.x + 295, b.y + 400)
      await ed.wait(700)
      await ed.key('Control+a')
      await ed.type('绝密资料')
      await ed.key('Escape'); await ed.key('Escape')
      await closeHeader(ed).catch(() => {})
      await ed.key('Escape')
      await ed.shot('C05-09-text')
      // The picture watermark of the next page is a header picture: open that header, select it and delete it.
      await ed.caretAt('图片水印页。')
      await ed.reveal()
      b = await ed.selStart()
      await ed.page.mouse.dblclick(b.x + 295, b.y - 50)
      await ed.wait(1000)
      await ed.page.mouse.click(b.x + 295, b.y + 463)
      await ed.wait(700)
      await ed.key('Delete')
      await ed.wait(700)
      await closeHeader(ed).catch(() => {})
      return { grade: '部分', note: '双击页眉进入编辑，选中页面中央的“内部资料”艺术字水印改为“绝密资料”，只影响本节；再进入图片水印页的页眉选中图片水印按 Delete 删除。布局 → 水印 → 自定义水印能识别文字水印，但改字会套用到全文所有节，且不识别图片水印，只能进页眉直接改' }
    } },
  ],
  'C06-页眉页脚与页码': [
    { id: 'C06-01', async run(ed) {
      await ed.find('首页页眉：仅本节第一页显示')
      await ed.key('End'); await ed.type('（已修改）')
      await ed.shot('C06-01-edited')
      await ed.tab('页眉和页脚')
      await ed.frame.locator('#slot-chk-diff-first label').first().click()
      await ed.wait(600)
      await closeHeader(ed)
      return { grade: '可编辑', note: '进入首页页眉在末尾加“（已修改）”，再在页眉和页脚选项卡取消“首页不同”，本节首页改显示非首页页眉' }
    } },
    { id: 'C06-02', async run(ed) {
      await ed.find('奇数页页脚')
      await ed.key('End'); await ed.type('（奇数页已改）')
      await ed.find('偶数页页脚')
      await ed.key('End'); await ed.type('（偶数页已改）')
      await closeHeader(ed)
      return { grade: '可编辑', note: '进入页脚分别在奇数页页脚与偶数页页脚末尾追加文字，两套页脚各自保留' }
    } },
    { id: 'C06-03', async run(ed) {
      const link = ed.frame.locator('label').filter({ visible: true }).filter({ hasText: /^\s*链接到上一个\s*$/ }).first()
      await ed.caretAt('第二节：页眉沿用第一节')
      await ed.reveal()
      let b = await ed.selStart()
      await ed.page.mouse.dblclick(b.x + 295, b.y - 31)
      await ed.wait(1000)
      await link.click()
      await ed.wait(700)
      await ed.dismiss()
      await ed.key('End')
      await ed.type('（已断开并修改）')
      await ed.shot('C06-03-unlinked')
      await closeHeader(ed)
      await ed.caretAt('第二节：页眉沿用第一节')
      await ed.reveal()
      b = await ed.selStart()
      await ed.page.mouse.dblclick(b.x + 295, b.y - 31)
      await ed.wait(1000)
      await link.click()
      await ed.wait(700)
      await ed.dismiss()
      await closeHeader(ed)
      return { grade: '可编辑', note: '双击第二节页眉，取消 页眉和页脚 → 链接到上一个 后在页眉末尾加字，第一节不受影响；再勾选链接到上一个，第二节页眉恢复为与第一节相同' }
    } },
    { id: 'C06-04', async run(ed) {
      await ed.find('C06-04 前言')
      await ed.key('End')
      await ed.tab('页眉和页脚')
      await ed.button('tlbtn-insertpagenum-1 button')
      await ed.menu('页面编号')
      await ed.choose('id-headerfooter-combo-format', '1, 2, 3,...')
      await ed.spin('id-headerfooter-spin-from', '5')
      await ed.shot('C06-04-dialog')
      await ed.ok()
      await closeHeader(ed)
      return { grade: '可编辑', note: '页眉和页脚 → 页码 → 页面编号：前言节数字格式由 I, II 改为 1, 2，开始于改为 5，页脚显示 5、6' }
    } },
    { id: 'C06-05', async run(ed) {
      await ed.caretAt('本探针跨 2 页。页脚为')
      await ed.tab('插入')
      await ed.button('tlbtn-headerfooter-0 button'); await ed.menu('编辑页脚')
      await ed.key('Control+End'); await ed.key('Enter')
      await ed.tab('页眉和页脚')
      await ed.type('第 ')
      await ed.button('tlbtn-insertpagenum-1 button'); await ed.menu('到当前位置')
      await ed.type(' 页 共 ')
      await ed.button('tlbtn-insertpagenum-1 button'); await ed.menu('页数')
      await ed.type(' 页')
      await ed.shot('C06-05-edited')
      await closeHeader(ed)
      return { grade: '可编辑', note: '插入 → 页眉和页脚 → 编辑页脚，在页脚新起一行输入“第 ”，页眉和页脚 → 页码 → 到当前位置插入页码，再输入“ 页 共 ”并插入“页数”，得到“第 X 页 共 Y 页”' }
    } },
    { id: 'C06-06', async run(ed) {
      await ed.caretAt('页眉中依次包含：嵌入型图片')
      await ed.reveal()
      const b = await ed.selStart()
      await ed.page.mouse.dblclick(b.x + 95, b.y - 128)
      await ed.wait(1000)
      // The floating picture B sits at the right end of the header; drag it towards the middle.
      const px = b.x + 610, py = b.y - 166
      await ed.page.mouse.click(px, py)
      await ed.wait(500)
      await ed.page.mouse.move(px, py); await ed.page.mouse.down()
      await ed.page.mouse.move(px - 55, py + 5, { steps: 6 }); await ed.page.mouse.move(px - 115, py + 10, { steps: 6 }); await ed.page.mouse.up()
      await ed.wait(800)
      await ed.page.mouse.click(b.x + 495, b.y - 92)
      await ed.wait(400)
      await ed.key('End'); await ed.key('Shift+Home')
      await ed.type('内部')
      await ed.shot('C06-06-header')
      await closeHeader(ed)
      return { grade: '可编辑', note: '双击页眉进入编辑，拖动右侧浮动图片向左移动；点进页眉表格单元格把“公开”改为“内部”，其余页眉内容不变' }
    } },
    { id: 'C06-07', async run(ed) {
      await ed.caretAt('本节页眉与页脚距页面边界均为 1 cm')
      await ed.reveal()
      const b = await ed.selStart()
      await ed.page.mouse.dblclick(b.x + 255, b.y - 118)
      await ed.wait(1000)
      await ed.spin('slot-spin-header-top', '45')
      await ed.page.mouse.click(b.x + 295, b.y - 117)
      await ed.wait(300)
      await paraAdvanced(ed, '边框和填充')
      const d = ed.dialog()
      await d.locator('.combo-border-size button, .combo-border-size .dropdown-toggle').first().click()
      await ed.wait(300)
      await d.locator('.combo-border-size li').filter({ hasText: /^\s*1\.5 磅\s*$/ }).first().click()
      await ed.wait(300)
      await d.locator('[aria-label="边框颜色"]').first().click()
      await ed.wait(400)
      await ed.color('FF0000')
      await d.locator('[aria-label="仅设置底部边框"]').first().click()
      await ed.wait(400)
      await ed.shot('C06-07-dialog')
      await ed.ok()
      await closeHeader(ed)
      return { grade: '部分', note: '双击页眉，页眉和页脚 → 页眉顶端距离由 28.35 改为 45 磅，页眉下移；右键页眉段落 → 段落高级设置 → 边框和填充把下框线改为 1.5 磅红色。边框只有粗细和颜色，没有双线等线型，原双线下框线显示为单线' }
    } },
  ],
  'C07-表格': [
    { id: 'C07-01', async run(ed) {
      await ed.caretAt('横向合并 2 列')
      await ed.context('拆分单元格')
      const rows = ed.dialog().locator('input').filter({ visible: true }).nth(1)
      await rows.click({ clickCount: 3 }); await rows.fill('1'); await ed.key('Tab')
      await ed.shot('C07-01-split')
      await ed.ok()
      // Drag from B3 into C3 to select the two cells.
      await ed.find('C3'); const c3 = await ed.selStart()
      await ed.find('B3'); const b3 = await ed.selStart()
      // Collapse the search selection first, or the drag would move the selected text.
      await ed.key('ArrowLeft')
      await ed.page.mouse.move(b3.x, b3.y); await ed.page.mouse.down()
      // Same row, so C3 shares B3's y after any scrolling between the two searches.
      await ed.page.mouse.move(c3.x + 10, b3.y, { steps: 8 }); await ed.page.mouse.up()
      await ed.wait(500)
      await ed.contextAt(40, '合并单元格')
      return { grade: '可编辑', note: '右键 → 拆分单元格把“横向合并 2 列”拆回两格；选中 B3、C3 两格后右键 → 合并单元格合并为一格' }
    } },
    { id: 'C07-02', async run(ed) {
      await ed.caretAt('No.')
      await ed.context('插入', '下面的行')
      await ed.type('新增行')
      await ed.caretAt('No.')
      await ed.side('id-right-menu-table')
      const repeat = ed.frame.locator('#table-checkbox-repeat-row label').first()
      await repeat.click(); await ed.wait(800)
      await ed.shot('C07-02-repeat-off')
      await repeat.click(); await ed.wait(800)
      return { grade: '可编辑', note: '右键 → 插入 → 下面的行在标题行下新增一行；右侧表格设置“在每页顶部重复标题行”可关闭再打开，第 2 页标题行随之消失与恢复' }
    } },
    { id: 'C07-05', async run(ed) {
      await ed.find('C07-05')
      return { grade: '不可用', note: '斜线表头的斜线未显示；表格右键菜单、表格高级设置的边框与背景中都没有斜线边框，无从修改' }
    } },
    { id: 'C07-06', async run(ed) {
      // The second cell of the second row carries no own margin: give it a 1 cm left margin.
      await ed.caretAt('默认')
      await ed.contextAt(14, '表格高级设置')
      await ed.wait(800)
      await ed.dialogTab('单元格')
      await ed.check('使用默认页边距')
      await ed.field('左', '28.35 磅')
      await ed.shot('C07-06-dialog')
      await ed.ok()
      await ed.caretAt('默认', 2)
      await ed.contextAt(14, '文字对齐', '中间')
      await ed.caretAt('顶端对齐')
      await ed.contextAt(14, '文字对齐', '底部')
      await ed.caretAt('竖排文字')
      await ed.contextAt(14, '文字方向', '向上旋转文字')
      return { grade: '可编辑', note: '右键单元格 → 表格高级设置 → 单元格：取消使用默认页边距，左边距设为 1 cm；右键 → 文字对齐 把一格改为垂直居中、“顶端对齐”格改为底端；右键 → 文字方向 把竖排文字格改为向上旋转，均即时生效' }
    } },
    { id: 'C07-07', async run(ed) {
      await ed.find('列宽固定为 5.29 cm')
      await ed.reveal()
      const b = await ed.selStart()
      // The border between the first two columns lies just left of the second cell's text (cell margin 0.19 cm).
      const x = b.x - 9
      await ed.page.mouse.move(x, b.y); await ed.wait(300)
      await ed.page.mouse.down(); await ed.page.mouse.move(x + 20, b.y, { steps: 5 }); await ed.page.mouse.move(x + 45, b.y, { steps: 5 }); await ed.page.mouse.up()
      await ed.wait(800)
      await ed.shot('C07-07-dragged')
      await ed.caretAt('列宽固定为 5.29 cm')
      await ed.side('id-right-menu-table')
      await ed.frame.locator('#table-checkbox-autofit label').first().click()
      await ed.wait(800)
      return { grade: '可编辑', note: '鼠标拖动第一、二列间的边框加宽第一列；右侧表格设置勾选“根据内容自动调整大小”，固定列宽表格改为随内容调整' }
    } },
    { id: 'C07-09', async run(ed) {
      await ed.caretAt('四边无边框')
      await ed.side('id-right-menu-table')
      await ed.choose('table-combo-border-size', '1.5 磅')
      await ed.frame.locator('#table-border-color-btn').first().click(); await ed.wait(400)
      await ed.color('FF0000')
      await ed.frame.locator('#table-button-border-outer').first().click(); await ed.wait(600)
      await ed.frame.locator('#table-back-color-btn').first().click(); await ed.wait(400)
      await ed.color('FFFF00')
      return { grade: '可编辑', note: '右侧表格设置：给“四边无边框”单元格加 1.5 磅红色外框，底纹设为黄色' }
    } },
    { id: 'C07-10', async run(ed) {
      // Each table sits in its own paragraph after a caption; click into its first cell by the caption position.
      const cellAfter = async caption => {
        await ed.find(caption); const c = await ed.selBox(); await ed.key('ArrowRight')
        return c
      }
      let c = await cellAfter('居中：')
      await ed.page.mouse.click(c.x + 240, c.y2 + 12)
      await ed.wait(300)
      await ed.page.mouse.click(c.x + 240, c.y2 + 12, { button: 'right' })
      await ed.wait(700)
      await ed.frame.locator('ul.dropdown-menu li > a').filter({ visible: true }).filter({ hasText: '表格高级设置' }).first().click()
      await ed.wait(800)
      await ed.dialogTab('文本环绕')
      // 对齐 offers 左、居中、右 as three picture buttons; the third is right.
      const box = await ed.dialog().locator('label, span').filter({ visible: true }).filter({ hasText: /^\s*从左缩进\s*$/ }).first().boundingBox()
      await ed.page.mouse.click(box.x - 50, box.y + 22)
      await ed.wait(300)
      await ed.shot('C07-10-right')
      await ed.ok()
      c = await cellAfter('左对齐并左缩进 1.48 cm：')
      await ed.page.mouse.click(c.x + 120, c.y2 + 12)
      await ed.wait(300)
      await ed.page.mouse.click(c.x + 120, c.y2 + 12, { button: 'right' })
      await ed.wait(700)
      await ed.frame.locator('ul.dropdown-menu li > a').filter({ visible: true }).filter({ hasText: '表格高级设置' }).first().click()
      await ed.wait(800)
      await ed.dialogTab('文本环绕')
      await ed.field('从左缩进', '70 磅')
      await ed.shot('C07-10-indent')
      await ed.ok()
      return { grade: '可编辑', note: '右键居中表格 → 表格高级设置 → 文本环绕 → 对齐选右，表格移到右侧；左缩进表格在同一处把“从左缩进”由 1.48 cm 改为 70 磅，表格随之右移' }
    } },
    { id: 'C07-11', async run(ed) {
      await ed.caretAt('1-3')
      await ed.contextAt(12, '插入', '右栏')
      await ed.wait(800)
      await ed.shot('C07-11-column')
      await ed.caretAt('2-3')
      await ed.contextAt(12, '删除', '单元格')
      await ed.wait(600)
      await ed.shot('C07-11-dialog')
      await ed.ok()
      return { grade: '部分', note: '右键“1-3” → 插入 → 右栏，各行增加一列；右键“2-3” → 删除 → 单元格（向左移动）删掉该格。插入列时第 3、5 行在跨列单元格前多出空格，3-2、5-2 的跨列位置右移一格，与上方各列错位' }
    } },
  ],
  'C08-图片与绘图': [
    { id: 'C08-01', async run(ed) {
      // The 12 × 9 cm picture is the only content of the paragraph after the caption; selecting that paragraph
      // as text gives the picture's box on screen.
      await ed.caretAfter('中央数字 1：')
      await ed.key('ArrowDown'); await ed.key('Home'); await ed.key('Shift+End')
      await ed.reveal()
      const b = await ed.selBox()
      await ed.key('ArrowLeft')
      await ed.page.mouse.click((b.x + b.x2) / 2, (b.y + b.y2) / 2)
      await ed.wait(500)
      // Drag the bottom-right handle outwards.
      const hx = b.x2 - 6, hy = b.y2
      await ed.page.mouse.move(hx, hy); await ed.wait(200); await ed.page.mouse.down()
      await ed.page.mouse.move(hx + 30, hy + 20, { steps: 6 }); await ed.page.mouse.move(hx + 60, hy + 45, { steps: 6 }); await ed.page.mouse.up()
      await ed.wait(800)
      await ed.shot('C08-01-resized')
      await ed.side('id-right-menu-image')
      await ed.frame.locator('#right-menu button').filter({ visible: true }).filter({ hasText: '替换图像' }).first().click()
      await ed.wait(400)
      const chooser = ed.page.waitForEvent('filechooser', { timeout: 15000 })
      chooser.catch(() => {})
      await ed.menu('从文件导入')
      await (await chooser).setFiles(join(SCRATCH, 'replace.png'))
      await ed.wait(3000)
      return { grade: '可编辑', note: '单击选中嵌入图片拖动右下角控点放大；右侧图片设置 → 替换图像 → 从文件导入换成另一张图片，仍为嵌入型' }
    } },
    { id: 'C08-02', async run(ed) {
      await ed.find('C08-02'); const title = await ed.selStart()
      await ed.find('【四周型】'); const para = await ed.selStart()
      await ed.key('ArrowLeft')
      // The square-wrapped picture sits at the left margin beside the first lines of its paragraph.
      const px = title.x + 40, py = para.y + 20
      await ed.page.mouse.click(px, py)
      await ed.wait(500)
      await ed.tab('布局')
      await ed.frame.locator('#toolbar .panel.active button').filter({ hasText: '环绕' }).first().click()
      await ed.wait(400)
      await ed.menu('上下型环绕')
      await ed.wait(600)
      await ed.shot('C08-02-wrapped')
      await ed.page.mouse.move(px, py); await ed.wait(200); await ed.page.mouse.down()
      await ed.page.mouse.move(px + 100, py + 10, { steps: 8 }); await ed.page.mouse.move(px + 200, py + 30, { steps: 8 }); await ed.page.mouse.up()
      await ed.wait(800)
      await ed.tab('开始')
      return { grade: '可编辑', note: '选中四周型图片，布局 → 环绕 → 上下型，正文移到图片下方；再用鼠标把图片拖向右下，正文随之重排' }
    } },
    { id: 'C08-05', async run(ed) {
      // The shapes wrap over two lines of one paragraph; the heart is the third shape of the second line.
      const r = await objectBox(ed, '预设形状与填充、线条（形状均为嵌入型）：')
      await ed.page.mouse.click(r.x + 289, r.y2 + 45)
      await ed.wait(600)
      await ed.side('id-right-menu-shape')
      await ed.frame.locator('#shape-back-color-btn button').first().click()
      await ed.wait(400)
      await ed.color('00B050')
      await ed.choose('shape-combo-border-size', '1.5 磅')
      await ed.frame.locator('#shape-border-color-btn button').first().click()
      await ed.wait(400)
      await ed.color('FF0000')
      await ed.frame.locator('#shape-combo-border-type .dropdown-toggle, #shape-combo-border-type button').first().click()
      await ed.wait(400)
      await ed.frame.locator('#shape-combo-border-type li > a').filter({ visible: true }).nth(2).click()
      await ed.wait(400)
      await ed.type('爱心')
      await ed.key('Escape')
      return { grade: '可编辑', note: '单击心形选中，右侧形状设置把填充改为绿色、边框改为 1.5 磅红色虚线，再直接输入“爱心”写入形状' }
    } },
    { id: 'C08-08', async run(ed) {
      await ed.caretAfter('框内两段文字，第一段加粗。')
      await ed.type('新增文字')
      await ed.side('id-right-menu-shape')
      await ed.choose('shape-combo-border-size', '3 磅')
      await ed.frame.locator('#shape-border-color-btn button').first().click()
      await ed.wait(400)
      await ed.color('FF0000')
      await ed.key('Escape')
      return { grade: '可编辑', note: '在浮动文本框第二段末尾输入“新增文字”；文本框保持选中，右侧形状设置把边框改为 3 磅红色' }
    } },
    { id: 'C08-12', async run(ed) {
      const b = await objectBox(ed, '模拟早期版本 Word 生成的文档：')
      // The VML row holds a rectangle, an oval and a triangle; the triangle is at its right end.
      await ed.page.mouse.click(b.x + 374, b.y2 - 23)
      await ed.wait(600)
      await ed.side('id-right-menu-shape')
      await ed.frame.locator('#shape-back-color-btn button').first().click()
      await ed.wait(400)
      await ed.color('FF0000')
      await ed.key('Escape')
      return { grade: '可编辑', note: '单击 VML 三角形选中，右侧形状设置把填充由绿色改为红色' }
    } },
  ],
  'C09-图表': [
    { id: 'C09-01', async run(ed) {
      const b = await objectBox(ed, '蓝、橙、灰三色并列。')
      await ed.page.mouse.click(b.x + 12, b.y + 12)
      await ed.wait(600)
      // 华东 第一季度 is cell B2 of the chart data.
      await editChartCell(ed, 1, 1, '60')
      await ed.page.mouse.click((b.x + b.x2) / 2, b.y + 22)
      await ed.wait(500)
      await ed.page.mouse.click((b.x + b.x2) / 2, b.y + 22)
      await ed.wait(500)
      await ed.key('End')
      await ed.type('（修订）')
      await ed.key('Escape'); await ed.key('Escape')
      await ed.tab('开始')
      return { grade: '可编辑', note: '选中柱形图，图表设计 → 编辑数据，在图表编辑器中把华东第一季度由 120 改为 60，柱子随之变矮；再单击图表标题进入文字编辑，在末尾加“（修订）”' }
    } },
    { id: 'C09-02', async run(ed) {
      let b = await objectBox(ed, '注册量为橙色虚线方块。')
      await ed.page.mouse.click(b.x + 12, b.y + 12)
      await ed.wait(600)
      // The settings panel shifts the page, so open it before taking positions inside the chart.
      await ed.side('id-right-menu-shape')
      b = await objectBox(ed, '注册量为橙色虚线方块。')
      await ed.page.mouse.click(b.x + 12, b.y + 12)
      await ed.wait(500)
      // A click on the line between the 1月 and 2月 markers selects the 访问量 series line.
      await ed.page.mouse.click(b.x + 124, b.y + 128)
      await ed.wait(700)
      await ed.frame.locator('#shape-border-color-btn button').first().click()
      await ed.wait(400)
      await ed.color('00B050')
      b = await objectBox(ed, '注册量为橙色虚线方块。')
      await ed.page.mouse.click(b.x + 12, b.y + 12)
      await ed.wait(500)
      // A click on the 1月 marker selects all markers of the series.
      await ed.page.mouse.click(b.x + 82, b.y + 139)
      await ed.wait(700)
      await ed.frame.locator('#shape-back-color-btn button').first().click()
      await ed.wait(400)
      await ed.color('00B050')
      await ed.frame.locator('#shape-border-color-btn button').first().click()
      await ed.wait(400)
      await ed.color('00B050')
      await ed.frame.locator('#slot-btn-chart-advanced-settings button').first().click()
      await ed.wait(1200)
      await ed.shot('C09-02-advanced')
      await ed.dialog().locator('button').filter({ hasText: /^取消$/ }).first().click()
      await ed.wait(400)
      await ed.key('Escape'); await ed.key('Escape')
      await ed.tab('开始')
      return { grade: '可编辑', note: '选中折线图后单击“访问量”折线，右侧形状设置把线条改为绿色；再单击该系列的数据标记，把标记填充和边框也改为绿色。图表高级设置只有显示/隐藏标记，没有标记形状和大小选项' }
    } },
    { id: 'C09-03', async run(ed) {
      const b = await objectBox(ed, '第一扇区从 12 点方向开始。')
      await ed.page.mouse.click(b.x + 12, b.y + 12)
      await ed.wait(600)
      // 产品丁 is cell B5 of the chart data.
      await editChartCell(ed, 4, 1, '30')
      await ed.frame.locator('#slot-btn-chart-elements button').first().click()
      await ed.wait(600)
      await ed.frame.locator('.dropdown-menu li > a').filter({ visible: true }).filter({ hasText: '数据标签' }).first().hover()
      await ed.wait(600)
      await ed.frame.locator('.dropdown-menu li > a').filter({ visible: true }).filter({ hasText: /^\s*居中\s*$/ }).first().click()
      await ed.wait(1000)
      await ed.key('Escape'); await ed.key('Escape')
      await ed.tab('开始')
      return { grade: '部分', note: '选中饼图，图表设计 → 编辑数据把产品丁由 14 改为 30，各扇区比例正确重算；图表元素 → 数据标签 → 居中 可移动标签，但标签随即多出“3000%”式的值，图表高级设置的数据标签只有系列名称、分类名称、值，没有百分比选项，无法保持原“类别：百分比”标签' }
    } },
  ],
  'C10-域与引用': [
    { id: 'C10-01', async run(ed) {
      await ed.caretAfter('更新目录后应出现新条目。')
      await ed.key('End'); await ed.key('Enter')
      await ed.style('标题 2')
      await ed.type('新增小节')
      await ed.wait(400)
      await ed.find('适用对象')
      await ed.tab('引用')
      await ed.frame.locator('#toolbar .panel.active button').filter({ hasText: '更新表格' }).first().click()
      await ed.wait(600)
      // Updating asks whether to refresh page numbers only or the whole table.
      const whole = ed.dialog().locator('label, .radiobox').filter({ hasText: '更新整个目录' })
      if (await whole.count()) { await whole.first().click(); await ed.ok() }
      await ed.wait(800)
      await ed.tab('开始')
      return { grade: '可编辑', note: '本页末尾回车，套用“标题 2”输入新标题；引用 → 更新表格 → 更新整个目录，目录出现新条目并带页码' }
    } },
    { id: 'C10-02', async run(ed) {
      // Insert a caption above the first table of chapter 2; the later table captions renumber.
      await ed.caretAt('名称')
      await ed.contextAt(14, '插入标题')
      await ed.wait(800)
      await ed.frame.locator('#caption-btn-add button, #caption-btn-add').first().click()
      await ed.wait(600)
      await ed.page.keyboard.type('表')
      await ed.ok()
      await ed.frame.locator('#caption-combo-position .dropdown-toggle, #caption-combo-position button').first().click()
      await ed.wait(300)
      await ed.frame.locator('#caption-combo-position li > a').filter({ hasText: '以前' }).first().click()
      await ed.wait(300)
      await ed.dialog().locator('label').filter({ visible: true }).filter({ hasText: /^\s*包括章节编号\s*$/ }).first().click()
      await ed.wait(400)
      await ed.shot('C10-02-dialog')
      await ed.ok()
      await ed.type(' 新增清单')
      return { grade: '可编辑', note: '右键表格 → 插入标题：添加标签“表”、位置选在之前、勾选包括章节编号，插入“表 2-2 新增清单”，其后两个表题注自动顺延为 2-3、2-4' }
    } },
    { id: 'C10-03', n: 2, async run(ed) {
      await ed.caretAfter('被引用位置。')
      await ed.type('新增引用：见')
      await ed.tab('引用')
      await ed.frame.locator('#toolbar .panel.active button').filter({ hasText: '交叉引用' }).first().click()
      await ed.wait(800)
      await ed.choose('id-dlg-cross-type', '标题')
      await ed.wait(400)
      await ed.frame.locator('#id-dlg-cross-list .list-item, #id-dlg-cross-list .item').filter({ hasText: '1.2 范围' }).first().click()
      await ed.wait(300)
      await ed.dialog().locator('button').filter({ hasText: /^插入$/ }).click()
      await ed.wait(600)
      await ed.dialog().locator('button').filter({ hasText: /^关闭$/ }).click()
      await ed.wait(600)
      // Rename the heading inside its text, then update the new reference field.
      await ed.caretAt('本节标题被 C10-03 交叉引用')
      await ed.key('ArrowUp'); await ed.key('Home'); await ed.key('ArrowRight'); await ed.key('Shift+ArrowRight')
      await ed.type('围（修订）')
      await ed.caretAfter('新增引用：见')
      await ed.key('Shift+ArrowRight'); await ed.key('Shift+ArrowRight')
      await ed.contextAt(6, '更新字段')
      await ed.wait(800)
      await ed.tab('开始')
      return { grade: '可编辑', note: '引用 → 交叉引用，类型选标题、引用标题文本，插入对“1.2 范围”的新引用；把标题改为“范围（修订）”后右键引用 → 更新字段，引用文字随之更新' }
    } },
    { id: 'C10-04', async run(ed) {
      await ed.find('https://example.com/')
      await ed.context('链接', '编辑链接')
      await ed.wait(600)
      const url = ed.frame.locator('#id-dlg-hyperlink-url input')
      await url.fill('https://example.net/')
      await ed.frame.locator('#id-dlg-hyperlink-display input').fill('https://example.net/')
      await ed.shot('C10-04-link-dialog')
      await ed.ok()
      await ed.find('书签位置与名称也要原样保留')
      await ed.tab('引用')
      await ed.frame.locator('#toolbar .panel.active button').filter({ hasText: '书签' }).first().click()
      await ed.wait(800)
      await ed.frame.locator('#bookmarks-txt-name input').fill('新书签')
      await ed.frame.locator('#bookmarks-btn-add button').first().click()
      await ed.wait(800)
      if (await ed.dialog().count()) { await ed.dialog().locator('button').filter({ hasText: /^关闭$/ }).first().click().catch(() => {}); await ed.wait(400) }
      await ed.find('指向其他页标题的内部链接')
      await ed.frame.locator('#toolbar .panel.active button').filter({ hasText: '链接' }).first().click()
      await ed.wait(800)
      await ed.frame.locator('#id-dlg-hyperlink-internal').click()
      await ed.wait(500)
      const target = ed.frame.locator('#id-dlg-hyperlink-list .tree-item').filter({ hasText: /^\s*新书签\s*$/ }).first()
      if (!await target.isVisible()) {
        await ed.frame.locator('#id-dlg-hyperlink-list .tree-item').filter({ hasText: /^\s*书签\s*$/ }).locator('.tree-caret').first().click()
        await ed.wait(300)
      }
      await target.click()
      await ed.wait(300)
      await ed.shot('C10-04-bookmark-link')
      await ed.ok()
      await ed.tab('开始')
      return { grade: '可编辑', note: '右键超链接 → 链接 → 编辑链接改地址为 https://example.net/；引用 → 书签新增“新书签”；再用引用 → 链接 → 放入文件中把一段文字链接到该书签' }
    } },
  ],
  'C11-脚注与尾注': [
    { id: 'C11-01', async run(ed) {
      await ed.find('第二处引用')
      await ed.key('ArrowRight')
      await ed.tab('引用')
      const notes = ed.frame.locator('#toolbar .panel.active .btn-group').filter({ hasText: '脚注' }).first()
      await notes.locator('> button.dropdown-toggle').click()
      await ed.wait(400)
      await ed.menu('插入脚注')
      await ed.wait(600)
      await ed.type('新增脚注，后续编号应顺延。')
      await ed.wait(400)
      await ed.shot('C11-01-inserted')
      await ed.find('第三处引用')
      await notes.locator('> button.dropdown-toggle').click()
      await ed.wait(400)
      await ed.menu('笔记设置')
      await ed.wait(800)
      const format = await ed.frame.locator('#note-settings-combo-format input').inputValue()
      const restart = await ed.frame.locator('#note-settings-combo-numbering input').inputValue()
      await ed.shot('C11-01-settings')
      await ed.comboIn('note-settings-combo-format', 'i, ii, iii,...')
      await ed.comboIn('note-settings-combo-numbering', '每页重编行号')
      await ed.comboIn('note-settings-combo-apply', '整个文件')
      await ed.dialog().locator('#note-settings-btn-apply').click()
      await ed.wait(800)
      await ed.tab('开始')
      return { grade: '部分', note: `引用 → 脚注 → 插入脚注可新增脚注，后续编号顺延；笔记设置把数字格式改为 i, ii, iii、每页重新编号后生效（“应用更改于”选“当前章节”时实际改到了文档最后一节，需选“整个文件”）。但原有带圈数字格式未显示（显示为 1、2、3），设置框格式栏显示为“${format}”、编号栏为“${restart}”，格式列表没有带圈数字，无法设回原格式` }
    } },
    { id: 'C11-02', async run(ed) {
      await ed.caretAfter('这是一条很长的脚注')
      await ed.type('（已修改）')
      await ed.caretAfter('续排部分的第二段')
      await ed.type('（续排处已修改）')
      return { grade: '可编辑', note: '直接在页面底部脚注区单击，在长脚注开头和续排到下一页的部分各加入文字，脚注随之重排' }
    } },
    { id: 'C11-03', async run(ed) {
      await ed.caretAfter('本节到此结束')
      await notesMenu(ed, '插入尾注')
      await ed.type('新增尾注。')
      await ed.shot('C11-03-inserted')
      // Move the endnotes to the document end and back to the section end through 笔记设置.
      for (const place of ['文档结束', '章节末尾']) {
        await ed.caretAfter('本节到此结束')
        await notesMenu(ed, '笔记设置')
        await ed.frame.locator('#note-settings-radio-end').click().catch(() => {})
        await ed.comboIn('note-settings-combo-endnote', place)
        await ed.comboIn('note-settings-combo-apply', '整个文件')
        await ed.shot(`C11-03-${place}`)
        await ed.dialog().locator('#note-settings-btn-apply').click()
        await ed.wait(1000)
      }
      await ed.tab('开始')
      return { grade: '可编辑', note: '引用 → 脚注下拉 → 插入尾注新增一条尾注；笔记设置选尾注，位置改为“文档结束”后尾注移到全文末尾，再改回“章节末尾”，尾注回到本节末尾' }
    } },
  ],
  'C12-审阅': [
    { id: 'C12-01', async run(ed) {
      await ed.find('会议定于')
      await ed.key('ArrowRight')
      await ed.tab('协作')
      const next = async () => { await ed.frame.locator('#btn-change-next').click(); await ed.wait(700); return ed.selected() }
      const first = await next()
      if (first !== '周二') throw new Error(`下一个修订是“${first}”`)
      await ed.shot('C12-01-deletion')
      await ed.frame.locator('#btn-change-reject > .btn-group > button').first().click()
      await ed.wait(700)
      // Rejecting moves the caret past the neighbouring insertion, so step back to it when 下一个 skips it.
      let second = await next()
      if (second !== '周四') { await ed.frame.locator('#btn-change-prev').click(); await ed.wait(700); second = await ed.selected() }
      if (second !== '周四') throw new Error(`下一个修订是“${second}”`)
      await ed.shot('C12-01-insertion')
      await ed.frame.locator('#btn-change-accept > .btn-group > button').first().click()
      await ed.wait(700)
      await ed.tab('开始')
      return { grade: '可编辑', note: '协作 → 下一个定位到删除修订“周二”，否决后恢复为普通文字；再按下一个定位到插入修订“周四”，同意后变为普通文字；其余修订保持不变' }
    } },
    { id: 'C12-02', async run(ed) {
      await ed.caretAt('这几个字改为加粗')
      await ed.key('ArrowRight')
      await ed.tab('协作')
      await ed.frame.locator('#btn-change-next').click()
      await ed.wait(700)
      const got = await ed.selected()
      if (got !== '这几个字改为加粗') throw new Error(`下一个修订是“${got}”`)
      await ed.frame.locator('#btn-change-accept > .btn-group > button').first().click()
      await ed.wait(700)
      await ed.tab('开始')
      return { grade: '可编辑', note: '协作 → 下一个定位到“这几个字改为加粗”的格式修订，同意后保持加粗、修订标记消失，其余格式修订不变' }
    } },
    { id: 'C12-05', async run(ed) {
      await ed.frame.locator('#left-btn-comments').click()
      await ed.wait(800)
      const item = ed.frame.locator('#comments-box .item').filter({ hasText: '这里的数据来源需要补充说明' }).first()
      await item.locator('label.user-reply').click()
      await ed.wait(500)
      await item.locator('textarea').first().fill('已核对数据来源。')
      await item.locator('button').filter({ hasText: /^回复$/ }).first().click()
      await ed.wait(800)
      await ed.shot('C12-05-replied')
      await item.locator('.edit-ct .btn-resolve').first().click()
      await ed.wait(800)
      await ed.shot('C12-05-resolved')
      await ed.frame.locator('#left-btn-comments').click()
      await ed.wait(500)
      return { grade: '可编辑', note: '左侧批注面板：在第一条批注下“添加回复”输入回复并提交；再点该批注的解决按钮标为已解决；原已解决批注仍显示为已解决' }
    } },
    { id: 'C12-06', async run(ed) {
      await ed.caretAt('四位审阅者在同一段')
      await ed.tab('协作')
      await ed.frame.locator('#btn-change-next').click()
      await ed.wait(700)
      const got = await ed.selected()
      if (got !== '第一阶段') throw new Error(`下一个修订是“${got}”`)
      await ed.shot('C12-06-author')
      await ed.frame.locator('#btn-change-accept > .btn-group > button').first().click()
      await ed.wait(700)
      await ed.tab('开始')
      return { grade: '部分', note: '协作选项卡的同意只有“当前更改/所有更改”，显示模式也没有按审阅者筛选；只能用下一个逐条查看气球中的作者，手动同意审阅者甲的“第一阶段”插入，无法一次只接受某一位作者的修订' }
    } },
  ],
  'C13-公式': [
    { id: 'C13-01', async run(ed) {
      // The inline equation E=mc^2 follows “质能方程”; a click just left of c puts the caret after m.
      await ed.find('质能方程')
      const b = await ed.selBox()
      await ed.key('ArrowRight')
      await ed.page.mouse.click(b.x2 + 41, (b.y + b.y2) / 2)
      await ed.wait(400)
      await ed.key('Shift+ArrowLeft')
      const got = await ed.selected()
      if (got !== 'm') throw new Error(`选中的是“${got}”`)
      await ed.type('M')
      return { grade: '可编辑', note: '单击行内公式 E=mc² 中 m 之后，选中 m 改为 M，公式其余部分不变' }
    } },
    { id: 'C13-02', async run(ed) {
      await ed.caretAfter('显示公式（独立成段，居中）：')
      await ed.key('ArrowDown'); await ed.key('Home'); await ed.key('Shift+End')
      const b = await ed.selBox()
      await ed.key('ArrowLeft')
      await ed.page.mouse.click(b.x2 - 13, (b.y + b.y2) / 2 + 2)
      await ed.wait(300)
      await ed.key('Shift+ArrowLeft')
      const got = await ed.selected()
      if (got !== 'c') throw new Error(`选中的是“${got}”`)
      await ed.type('d')
      await ed.find('(1)')
      await ed.key('ArrowLeft'); await ed.key('ArrowRight'); await ed.key('Shift+ArrowRight')
      await ed.type('3')
      return { grade: '可编辑', note: '单击显示公式 a²+b²=c² 中的 c 改为 d；公式右侧编号 (1) 是普通文字，直接改为 (3)' }
    } },
    { id: 'C13-03', async run(ed) {
      // Arrow keys walk the equation structure: four steps from the line start reach the numerator digit 1.
      await ed.caretAfter('上下标与 Word 一致')
      await ed.key('ArrowDown'); await ed.key('Home'); await ed.key('ArrowRight', 4); await ed.key('Shift+ArrowRight')
      await ed.type('2')
      await ed.caretAfter('上下标与 Word 一致')
      await ed.key('ArrowDown', 2); await ed.key('Home'); await ed.key('ArrowRight', 2); await ed.key('Shift+ArrowRight')
      await ed.context('显示度数')
      await ed.caretAfter('上下标与 Word 一致')
      await ed.key('ArrowDown', 2); await ed.key('Home'); await ed.key('ArrowRight', 2)
      await ed.type('4')
      return { grade: '可编辑', note: '光标移入分式分子把 x+1 改为 x+2；右键根式 → 显示度数，在出现的次数框输入 4，√(x+y) 变为四次根式' }
    } },
    { id: 'C13-04', async run(ed) {
      await ed.caretAfter('三阶矩阵（方括号）：')
      await ed.key('ArrowDown'); await ed.key('Home'); await ed.key('ArrowRight', 5); await ed.key('Shift+ArrowRight')
      await ed.type('5')
      await ed.caretAfter('按 & 对齐）：')
      await ed.key('ArrowDown'); await ed.key('Home'); await ed.key('ArrowRight', 8)
      await ed.context('在之后插入方程式')
      await ed.caretAfter('按 & 对齐）：')
      await ed.key('ArrowDown'); await ed.key('Home'); await ed.key('ArrowRight', 15)
      await ed.type('0,x=0')
      return { grade: '可编辑', note: '矩阵左上角元素 1 改为 5；分段函数第一行右键 → 在之后插入方程式，在新增的空行输入“0,x=0”，花括号随之变为三行' }
    } },
    { id: 'C13-05', async run(ed) {
      const go = async k => {
        await ed.caretAfter('积分、求和与极限与 Word 一致')
        await ed.key('ArrowDown'); await ed.key('Home'); await ed.key('ArrowRight', k); await ed.key('Shift+ArrowRight')
      }
      await go(4); await ed.type('2')
      await go(2); await ed.type('1')
      return { grade: '可编辑', note: '光标移入定积分的上下限，把 ∫₀¹ 改为 ∫₁²，积分号与被积式不变' }
    } },
    { id: 'C13-06', async run(ed) {
      await ed.find('旧式公式对象：')
      await ed.key('ArrowRight'); await ed.key('Shift+ArrowRight')
      const c = await ed.selBox()
      await ed.key('ArrowLeft')
      const mid = (c.y + c.y2) / 2
      await ed.page.mouse.click((c.x + c.x2) / 2, mid)
      await ed.wait(600)
      await ed.shot('C13-06-selected')
      await ed.find('的图片。')
      const t = await ed.selBox()
      await ed.key('ArrowRight')
      await ed.page.mouse.move(c.x + 52, mid + 5); await ed.page.mouse.down()
      await ed.page.mouse.move(c.x + 150, mid + 10, { steps: 6 }); await ed.page.mouse.move(t.x2 + 4, (t.y + t.y2) / 2, { steps: 8 }); await ed.page.mouse.up()
      await ed.wait(800)
      return { grade: '可编辑', note: '旧式公式对象以预览图显示，单击可选中（出现控点），按住拖到段落末尾完成移动；双击不能进入公式编辑，内容不可改' }
    } },
  ],
  'C14-中文特殊排版': [
    { id: 'C14-01', async run(ed) {
      await ed.find('C14-01')
      await ed.tab('插入')
      await ed.shot('C14-01-insert')
      await ed.tab('开始')
      return { grade: '不可用', note: '拼音指南的拼音不显示；开始、插入选项卡中都没有拼音指南入口，无从修改' }
    } },
  ],
  'C15-控件与对象': [
    { id: 'C15-01', async run(ed) {
      await ed.caretAfter('纯文本控件内容')
      await ed.type('（已输入）')
      // Clicking into a content control shows its drop-down arrow just right of the control.
      await ed.find('选项二')
      let b = await ed.selBox()
      await ed.key('ArrowLeft')
      await ed.page.mouse.click(b.x + 10, (b.y + b.y2) / 2)
      await ed.wait(700)
      await ed.page.mouse.click(b.x2 + 11, (b.y + b.y2) / 2)
      await ed.wait(700)
      await ed.frame.locator('.dropdown-menu li > a, .dropdown-menu li').filter({ visible: true }).filter({ hasText: /^\s*选项三\s*$/ }).first().click()
      await ed.wait(600)
      await ed.find('2026年3月15日')
      b = await ed.selBox()
      await ed.key('ArrowLeft')
      await ed.page.mouse.click(b.x + 20, (b.y + b.y2) / 2)
      await ed.wait(700)
      await ed.page.mouse.click(b.x2 + 12, (b.y + b.y2) / 2)
      await ed.wait(800)
      await ed.shot('C15-01-calendar')
      await ed.frame.locator('.calendar-content .number-day[data-number="20"][data-month="2"]').filter({ visible: true }).first().click()
      await ed.wait(700)
      await ed.find('复选框：已选 ')
      const on = await ed.selBox()
      await ed.key('ArrowRight')
      await ed.find('，未选 ')
      const off = await ed.selBox()
      await ed.key('ArrowRight')
      await ed.page.mouse.click(off.x2 + 6, (off.y + off.y2) / 2)
      await ed.wait(600)
      await ed.page.mouse.click(on.x2 + 6, (on.y + on.y2) / 2)
      await ed.wait(600)
      return { grade: '可编辑', note: '在纯文本控件中输入文字；单击下拉控件的箭头选“选项三”；日期控件弹出日历选 2026 年 3 月 20 日；单击两个复选框分别勾选与取消勾选，均生效' }
    } },
  ],
}

/**
 * Open one probe document, run its weight-3 probes and export it.
 * @param {import('@playwright/test').Browser} browser Shared browser.
 * @param {string} stem Document file name without extension.
 * @returns {Promise<object[]>} Verdict rows.
 */
async function runFile(browser, stem) {
  const file = join(BENCH, 'documents/probes/docx', `${stem}.docx`)
  const dir = join(resolve(dateArg), PRODUCT_DIR, stem, 'edit')
  await mkdir(dir, { recursive: true })
  const served = `bench-edit-${Date.now()}.docx`
  await copyFile(file, join(SERVE, 'files', served))
  const context = await browser.newContext({ viewport: { width: 1600, height: 1350 }, deviceScaleFactor: 1, acceptDownloads: true, locale: 'zh-CN' })
  const rows = []
  try {
    const page = await context.newPage()
    await page.goto(`${EDITOR}?file=${served}&key=${served.replace('.docx', '')}`, { waitUntil: 'load', timeout: 90000 })
    const frame = await (await page.waitForSelector('iframe', { timeout: 60000 })).contentFrame()
    await frame.waitForFunction(() => { try { return window.editor.getCountPages() > 0 } catch { return false } }, null, { timeout: 300000, polling: 500 })
    await page.waitForTimeout(3000)
    page.setDefaultTimeout(15000)
    const ed = new Editor(page, frame, dir)
    await ed.dismiss()
    await usePoints(ed)
    await page.mouse.click(800, 700)
    for (const probe of PLAN[stem]) {
      if (only.length && !only.includes(probe.id)) continue
      const row = { 探针: probe.id, 产品: PRODUCT }
      try {
        await ed.key('Escape')
        await ed.gotoProbe(probe.id, probe.n)
        await ed.shot(`${probe.id}-before`)
        const verdict = await probe.run(ed)
        await ed.key('Escape')
        if (verdict.page !== undefined) await ed.showPage(verdict.page)
        else await ed.gotoProbe(probe.id, probe.n).catch(() => {})
        await ed.shot(`${probe.id}-after`)
        Object.assign(row, { 编辑: verdict.grade, 说明: verdict.note })
      } catch (error) {
        if (process.env.DEBUG) console.error(error)
        await ed.shot(`${probe.id}-after`).catch(() => {})
        Object.assign(row, { 编辑: probe.onError?.grade || '部分', 说明: `${probe.onError?.note || '脚本未完成全部动作'}（${String(error.message).split('\n')[0].slice(0, 120)}）` })
        await ed.key('Escape'); await ed.key('Escape')
      }
      console.log(JSON.stringify(row))
      rows.push(row)
    }
    try {
      await exportDocx(ed, join(dir, 'export-ops.docx'))
    } catch (error) {
      for (const row of rows) row.说明 += '；导出 DOCX 失败'
      console.error('export failed', stem, error.message)
    }
  } finally {
    await context.close()
  }
  return rows
}

/**
 * Quote a CSV field.
 * @param {string} v Value.
 * @returns {string} Field.
 */
const csv = v => /[",\n]/.test(v) ? `"${String(v).replace(/"/g, '""')}"` : String(v)

const browser = await chromium.launch({ headless: true })
try {
  await mkdir(join(SCRATCH, 'verdicts'), { recursive: true })
  for (const stem of Object.keys(PLAN).filter(s => !stems.length || stems.some(p => s.startsWith(p)))) {
    const rows = await runFile(browser, stem)
    const store = join(SCRATCH, 'verdicts', `${stem}.json`)
    const old = JSON.parse(await readFile(store, 'utf8').catch(() => '[]'))
    const merged = [...old.filter(r => !rows.some(n => n.探针 === r.探针)), ...rows]
    await writeFile(store, JSON.stringify(merged, null, 1))
  }
} finally {
  await browser.close()
}
// Rebuild the CSV from every file's verdicts, in catalog order.
const all = []
for (const f of (await readdir(join(SCRATCH, 'verdicts'))).sort()) all.push(...JSON.parse(await readFile(join(SCRATCH, 'verdicts', f), 'utf8')))
all.sort((a, b) => a.探针.localeCompare(b.探针))
await mkdir(join(resolve(dateArg), 'edit'), { recursive: true })
const lines = ['探针,产品,编辑,说明', ...all.map(r => [r.探针, r.产品, r.编辑, r.说明].map(csv).join(','))]
await writeFile(join(resolve(dateArg), 'edit', `${PRODUCT_DIR}.csv`), '﻿' + lines.join('\n') + '\n')
console.log(`rows: ${all.length}`)
