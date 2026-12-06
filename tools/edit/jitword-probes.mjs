// Per-probe UI steps for tools/edit/jitword.mjs. Each step receives the editor page, performs the catalog `op`
// through JitWord's own UI and returns a short note read back from the page (never a judgement by itself).
import { deflateSync } from 'node:zlib'
import { select, caret, tab, tool, pick, arrow, hexColor, swatch, popText, locate } from './jitword.mjs'

/**
 * Read the computed style of the element holding a text occurrence (read-only check).
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string|{after:string,text:string}} text Text to look up.
 * @param {string[]} props CSS properties to report.
 * @returns {Promise<string>} "prop=value" pairs.
 */
export async function css(page, text, props) {
  await locate(page, text)
  return page.evaluate(({ text, props }) => {
    const el = document.querySelector('.ProseMirror')
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT)
    const nodes = []; let full = ''
    while (w.nextNode()) { nodes.push([w.currentNode, full.length]); full += w.currentNode.textContent }
    let idx = typeof text === 'object' ? full.indexOf(text.text, full.indexOf(text.after) + text.after.length) : full.indexOf(text)
    const node = nodes.filter(n => n[1] <= idx).pop()[0]
    const cs = getComputedStyle(node.parentElement)
    const tags = []; let e = node.parentElement; while (e && e !== el) { tags.push(e.tagName.toLowerCase()); e = e.parentElement }
    return props.map(p => p + '=' + (p === 'tags' ? tags.join('<') : p === 'p' ? JSON.stringify(e && node.parentElement.closest('p')?.getAttribute('style')) : cs.getPropertyValue(p))).join('; ')
  }, { text, props })
}

/**
 * Open the font family list (the control left of the size box) and choose a font.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} name Font name in the list.
 * @returns {Promise<void>}
 */
async function fontFamily(page, name) {
  const trigger = page.locator('.px-editor-categorized-toolbar .px-editor-special-button__font-size-trigger').filter({ visible: true }).first()
  await trigger.scrollIntoViewIfNeeded()
  const size = await trigger.boundingBox()
  await page.mouse.click(size.x - 30, size.y + size.height / 2)
  await page.waitForTimeout(600)
  await pick(page, name)
}

/**
 * Open the font size list and choose an entry.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} label Entry such as "小四 (12)" or "20".
 * @returns {Promise<void>}
 */
async function fontSize(page, label) {
  const trigger = page.locator('.px-editor-categorized-toolbar .px-editor-special-button__font-size-trigger').filter({ visible: true }).first()
  await trigger.scrollIntoViewIfNeeded()
  const size = await trigger.boundingBox()
  await page.mouse.click(size.x + size.width - 10, size.y + size.height / 2)
  await page.waitForTimeout(600)
  await pick(page, label)
}

/**
 * Fill the number box of the open popover, optionally choosing a unit button first, then confirm.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} value Value to type.
 * @param {string} [unit] Unit button label such as pt.
 * @param {number} [nth] Which input of the popover to fill.
 * @returns {Promise<void>}
 */
async function popFill(page, value, unit, nth = 0) {
  const pop = page.locator('.tippy-content').filter({ visible: true }).last()
  if (unit) await pop.getByText(unit, { exact: true }).first().click()
  const input = pop.locator('input').nth(nth)
  await input.click(); await input.press('ControlOrMeta+a'); await input.pressSequentially(value, { delay: 30 })
  await page.waitForTimeout(200)
}

/**
 * Click the confirm button of the open popover.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} [label] Button label.
 * @returns {Promise<void>}
 */
async function popOk(page, label = '确定') {
  await page.locator('.tippy-content').filter({ visible: true }).last().getByText(label, { exact: true }).last().click()
  await page.waitForTimeout(600)
}

/**
 * Open the paragraph type list right of the 段落/一级标题 buttons and return its entries.
 * @param {import('@playwright/test').Page} page Editor page.
 * @returns {Promise<string>} Entries.
 */
async function styleList(page) {
  const b = await page.locator('.px-editor-categorized-toolbar .px-editor-button').filter({ hasText: '一级标题' }).filter({ visible: true }).first().boundingBox()
  await page.mouse.click(b.x + b.width + 18, b.y + b.height / 2)
  await page.waitForTimeout(700)
  return popText(page)
}

/**
 * Fill one row of the Word numbering settings panel (编号 dropdown) by its label.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} label Row label, e.g. 模板 or 起始值.
 * @param {string} value Value to type.
 * @returns {Promise<void>}
 */
async function numberField(page, label, value) {
  // The panel is a flat label/control grid: 起始值, 格式, 模板, 对齐, 后缀, 编号位置, 文本缩进.
  const pop = page.locator('.tippy-content').filter({ hasText: 'Word 编号设置' }).filter({ visible: true }).last()
  const input = { 起始值: pop.locator('input[type=number]').nth(0), 模板: pop.locator('input:not([type=number])').nth(0), 编号位置: pop.locator('input[type=number]').nth(1), 文本缩进: pop.locator('input[type=number]').nth(2) }[label]
  await input.click(); await input.fill(''); await input.pressSequentially(value, { delay: 30 })
  await page.waitForTimeout(200)
}

/**
 * Open 页面设置 from the right-hand tool strip (gear icon) and read its values.
 * @param {import('@playwright/test').Page} page Editor page.
 * @returns {Promise<string>} Visible input values of the dialog.
 */
async function pageSetup(page) {
  await page.mouse.click(120, 700)
  await page.mouse.move(1558, 546); await page.waitForTimeout(300)
  await page.mouse.click(1558, 546)
  await page.getByText('页边距', { exact: true }).first().waitFor({ timeout: 10000 })
  await page.waitForTimeout(500)
  return pageSetupValues(page)
}

/**
 * Read the page setup inputs, opening the dialog when it is closed (read-only).
 * @param {import('@playwright/test').Page} page Editor page.
 * @returns {Promise<string>} Values such as "21.0,29.7,3.0,3.5,3.0,2.6".
 */
async function pageSetupValues(page) {
  const open = await page.getByText('页边距', { exact: true }).filter({ visible: true }).count()
  if (!open) { await pageSetup(page); const v = await pageSetupValues(page); await page.getByRole('button', { name: '取消' }).last().click(); return v }
  return page.evaluate(() => [...document.querySelectorAll('input')].filter(e => e.offsetParent && /^[\d.]+$/.test(e.value)).map(e => e.value).slice(2).join(','))
}

/**
 * Scroll the sheet's header or footer layer into view and return its box.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {'header'|'footer'} which Layer.
 * @returns {Promise<{x:number,y:number,width:number,height:number}>} Viewport box.
 */
async function headerFooter(page, which) {
  const layer = page.locator(`.px-hf-${which}`).first()
  await layer.scrollIntoViewIfNeeded()
  await page.waitForTimeout(600)
  return layer.boundingBox()
}

/**
 * Report whether the 插入 ribbon offers an entry matching a pattern.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {RegExp} pattern Label pattern.
 * @returns {Promise<string>} Finding.
 */
async function insertHas(page, pattern) {
  await tab(page, '插入')
  const text = (await page.locator('.px-editor-categorized-toolbar').innerText()).replace(/\s+/g, ' ').replace(/^.*专业模式 /, '')
  await tab(page, '开始')
  return (pattern.test(text) ? 'insert has entry: ' : 'no matching entry in 插入: ') + text
}

/**
 * Click a button of the table bubble menu (icon-only) by hovering each one until its tooltip matches.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} tip Tooltip text such as 合并单元格.
 * @returns {Promise<void>}
 */
async function tableButton(page, tip) {
  // A text selection inside a cell shows the text bubble beside the table bubble; use the one with 合并/拆分 icons.
  const menus = page.locator('.px-editor-bubble-menu').filter({ visible: true })
  let menu = menus.last()
  for (let k = 0; k < await menus.count(); k++) if (await menus.nth(k).locator('button').count() >= 14 && !(await menus.nth(k).innerText()).includes('AI')) menu = menus.nth(k)
  const buttons = menu.locator('button')
  const n = await buttons.count()
  for (let i = 0; i < n; i++) {
    const box = await buttons.nth(i).boundingBox()
    await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2, { steps: 3 })
    await page.waitForTimeout(700)
    // Only trust a tooltip centred on this button; a stale tooltip of the previous button can still be fading out.
    const shown = await page.evaluate(cx => [...document.querySelectorAll('[role=tooltip], .tippy-content, [class*=tooltip]')]
      .filter(e => e.offsetParent && e.innerText.trim() && Math.abs(e.getBoundingClientRect().left + e.getBoundingClientRect().width / 2 - cx) < 24)
      .map(e => e.innerText.trim()).pop() || '', box.x + box.width / 2)
    if (shown === tip) { await buttons.nth(i).click(); await page.waitForTimeout(700); return }
  }
  throw new Error('table button not found: ' + tip)
}

/**
 * Drag-select table cells from one text to another.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string|{after:string,text:string}} from First cell text.
 * @param {string|{after:string,text:string}} to Last cell text.
 * @param {string} [away] Text outside the table to click first, so an earlier cell selection and its bubble menu
 *   (which floats over the rows above the selection) are gone before the drag.
 * @returns {Promise<void>}
 */
async function cells(page, from, to, away) {
  if (away) await caret(page, away, 0, false)
  const a = await locate(page, from), b = await locate(page, to)
  await page.mouse.click(a.x2, a.y2); await page.waitForTimeout(250)
  await page.mouse.down()
  // A single cell becomes a cell selection only after the drag leaves it and comes back.
  if (from === to) await page.mouse.move(a.x2, a.y2 + 60, { steps: 8 })
  await page.mouse.move(b.x2, b.y2, { steps: 8 }); await page.mouse.up()
  await page.waitForTimeout(700)
}

/**
 * Read a table's cells with their spans (read-only).
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {number} index Table index in the document.
 * @returns {Promise<string>} Rows of "text[colspan x rowspan]".
 */
function tableText(page, index) {
  return page.evaluate(i => [...document.querySelectorAll('.ProseMirror table')[i].rows].map(r => [...r.cells].map(c => c.innerText.trim().slice(0, 12) + '[' + c.colSpan + 'x' + c.rowSpan + ']').join(' | ')).join(' / '), index)
}

/** Text to centre in the before/after screenshots when the probe heading is too far from the changed object. */
export const ANCHORS = {
  'C01-02': '三号 字号文字 Ag',
  'C02-01': '居中 center',
  'C02-02': '首行缩进 2 字符',
  'C02-03': '1.5 倍行距',
  'C02-04': '段前 1 行、段后 0.5 行',
  'C02-09': '标点挤压（文档设置',
  'C03-01': '继承层级 1：基于',
  'C03-02': '无样式段落：永和',
  'C03-05': '标题 1 + 直接格式',
  'C04-01': '缩略语',
  'C04-02': '第三级条目',
  'C04-03': '标题之间的正文段落',
  'C04-04': '中间插入的普通段落',
  'C04-06': 'Wingdings 方块',
  'C05-01': '第 2 页：A4 横向',
  'C05-02': '上边距 3.7 cm',
  'C05-03': '第 3 节：由',
  'C06-01': 'C06-01',
  'C06-02': 'C06-07',
  'C06-04': '前言第 2 页',
  'C06-05': '第 2 页：页脚应为',
  'C07-01': 'C07-01',
  'C07-02': 'No.',
  'C07-07': '列宽固定为',
  'C07-09': 'C07-09',
  'C08-01': 'C08-01',
  'C08-02': '【紧密型】',
  'C10-01': 'C10-01',
  'C10-04': '带屏幕提示的超链接',
  'C11-01': 'C11-01',
  'C12-01': 'C12-01',
  'C12-05': '第一条批注有一条回复',
  'C01-06': '加宽 3 磅：永和',
  'C02-06': '三段边框与底纹完全相同',
  'C02-10': '大纲 1 级：总体说明',
  'C05-04': '【两栏】分栏把版心',
  'C07-06': '表格级单元格边距',
  'C08-05': '预设形状与填充、线条',
  'C08-08': '下面两个文本框互相链接',
  'C08-12': 'VML 矩形文本框',
  'C10-02': '表 2-1 材料清单',
}

/**
 * Make a one-cell selection in a tall cell by dragging into a neighbouring cell and back.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {string} cell Text of the cell to select.
 * @param {string} neighbour Text of an adjacent cell.
 * @param {string} away Text outside the table to click first.
 * @returns {Promise<void>}
 */
async function oneCell(page, cell, neighbour, away) {
  await caret(page, away, 0, false)
  const a = await locate(page, cell), b = await locate(page, neighbour)
  await page.mouse.click(a.x2, a.y2); await page.waitForTimeout(250)
  await page.mouse.down(); await page.mouse.move(b.x2, b.y2, { steps: 8 }); await page.mouse.move(a.x2, a.y2, { steps: 8 }); await page.mouse.up()
  await page.waitForTimeout(700)
}

/**
 * Rewrite one formula through the LaTeX formula editor opened by double-clicking it.
 * @param {import('@playwright/test').Page} page Editor page.
 * @param {number} index Formula index in the document.
 * @param {string} latex New LaTeX source.
 * @returns {Promise<string>} The formula source read back after the edit.
 */
async function formula(page, index, latex) {
  const k = page.locator('.ProseMirror .katex').nth(index)
  await k.scrollIntoViewIfNeeded(); await page.waitForTimeout(400)
  const b = await k.boundingBox()
  await page.mouse.dblclick(b.x + b.width / 2, b.y + b.height / 2); await page.waitForTimeout(1200)
  const source = page.locator('textarea').filter({ visible: true }).last()
  await source.click(); await source.press('ControlOrMeta+a'); await source.press('Backspace')
  await source.pressSequentially(latex, { delay: 10 })
  await page.getByText('插入公式', { exact: true }).filter({ visible: true }).last().click()
  await page.waitForTimeout(1200)
  return page.evaluate(i => document.querySelectorAll('.ProseMirror .katex')[i]?.querySelector('annotation')?.textContent, index)
}

/**
 * Record that a probe's feature is not displayed, so no operation is attempted.
 * @param {string} what What is missing.
 * @returns {() => Promise<string>} Step returning the note.
 */
function missing(what) {
  return async () => 'not displayed: ' + what
}

/** @type {Record<string, (page: import('@playwright/test').Page, afterShot: string) => Promise<string|{note:string,shot:boolean}|void>>} */
export const PROBES = {
  // 开始 → 字体列表：中文段改黑体，英文段改 Arial。
  async 'C01-01'(page) {
    await select(page, { after: '宋体 + Times New Roman：', text: '永和九年，岁在癸丑。' })
    await fontFamily(page, '黑体')
    await select(page, { after: '宋体 + Times New Roman：永和九年，岁在癸丑。', text: 'The quick brown fox 0123456789' })
    await fontFamily(page, 'Arial')
    return [await css(page, { after: '宋体 + Times New Roman：', text: '永和' }, ['font-family']), await css(page, { after: '宋体 + Times New Roman：永和九年，岁在癸丑。', text: 'The quick' }, ['font-family'])].join(' / ')
  },
  // 开始 → 字号列表：先小四，再 20 磅。
  async 'C01-02'(page) {
    await select(page, '四号 字号文字 Ag')
    await fontSize(page, '小四 (12)')
    const a = await css(page, '四号 字号文字 Ag', ['font-size'])
    await select(page, '四号 字号文字 Ag')
    await fontSize(page, '20')
    return a + ' -> ' + await css(page, '四号 字号文字 Ag', ['font-size'])
  },
  // 开始 → 下划线下拉：单线改波浪线，颜色改红。
  async 'C01-03'(page) {
    const target = { after: '单线：', text: '永和九年，岁在癸丑。The quick brown fox 0123456789.' }
    await select(page, target)
    await arrow(page, '下划线')
    await pick(page, '波浪线')
    await select(page, target)
    await arrow(page, '下划线')
    await hexColor(page, '#FF0000')
    return await css(page, target, ['text-decoration-line', 'text-decoration-style', 'text-decoration-color', 'tags'])
  },
  // 开始 → 删除线：没有双删除线入口，只能加单删除线；再取消删除线。
  async 'C01-04'(page) {
    const target = { after: '判定：删除线与双删除线与 Word 一致', text: '删除线：' }
    await select(page, target)
    await tool(page, '删除线')
    const a = await css(page, target, ['tags', 'text-decoration-line'])
    await select(page, { after: '删除线：', text: '永和九年，岁在癸丑。' })
    await tool(page, '删除线')
    return 'added: ' + a + ' | removed: ' + await css(page, { after: '删除线：', text: '永和九年' }, ['tags', 'text-decoration-line'])
  },
  // 开始 → 上标（取消）→ 下标：把 m² 的 2 改为下标；位置提升没有入口。
  async 'C01-05'(page) {
    await select(page, { after: '面积 m', text: '2' })
    await tool(page, '上标')
    await select(page, { after: '面积 m', text: '2' })
    await tool(page, '下标')
    return await css(page, { after: '面积 m', text: '2' }, ['tags', 'vertical-align'])
  },
  // 开始 → 背景颜色：黄色突出显示改绿色，给灰色底纹行以外的一段加底纹（同一个背景颜色入口）。
  async 'C01-07'(page) {
    await select(page, { after: '黄色突出显示：', text: '永和九年，岁在癸丑。The quick brown fox 0123456789.' })
    await arrow(page, '背景颜色')
    await swatch(page, 'rgb(81, 207, 102)')
    await select(page, { after: '图案底纹：', text: '永和九年，岁在癸丑。' })
    await arrow(page, '背景颜色')
    await swatch(page, 'rgb(222, 226, 230)')
    return [await css(page, { after: '黄色突出显示：', text: '永和' }, ['background-color', 'tags']), await css(page, { after: '图案底纹：', text: '永和' }, ['background-color', 'tags'])].join(' / ')
  },
  // 开始 → 文字对齐下拉（第 5 个按钮为分散对齐）：居中段落改分散对齐。
  async 'C02-01'(page) {
    await caret(page, { after: '居中 center', text: '段落是版面' }, 0, false)
    await arrow(page, '文字对齐')
    await page.locator('.tippy-content').filter({ visible: true }).last().locator('button').nth(4).click()
    await page.waitForTimeout(500)
    return await css(page, { after: '居中 center', text: '段落是版面' }, ['p'])
  },
  // 开始 → 段落缩进对话框：首行 0、悬挂 2 em（2 字符），左缩进改为 2 em。
  async 'C02-02'(page) {
    await caret(page, { after: '首行缩进 2 字符排', text: '版引擎' }, 0, false)
    await arrow(page, '段落缩进')
    const pop = page.locator('.tippy-content').filter({ visible: true }).last()
    const rows = { 左缩进: '2', 首行: '0', 悬挂: '2' }
    for (const [label, value] of Object.entries(rows)) {
      const row = pop.locator('div', { hasText: label }).filter({ has: page.locator('select') }).last()
      await row.locator('select').selectOption('em')
      const input = row.locator('input')
      await input.click(); await input.press('ControlOrMeta+a'); await input.pressSequentially(value, { delay: 30 })
    }
    await popOk(page, '应用')
    return await css(page, { after: '首行缩进 2 字符排', text: '版引擎' }, ['p'])
  },
  // 开始 → 行距下拉：1.5 倍改固定值 20 pt；最小值 20 磅改 2 倍。
  async 'C02-03'(page) {
    await caret(page, { after: '1.5 倍行距', text: '段落是版面' }, 0, false)
    await arrow(page, '行距'); await pick(page, '固定值')
    await popFill(page, '20'); await popOk(page)
    await page.mouse.click(120, 700)
    await caret(page, { after: '最小值 20 磅', text: '段落是版面' }, 0, false)
    await arrow(page, '行距'); await pick(page, '2 倍')
    return [await css(page, { after: '1.5 倍行距', text: '段落是版面' }, ['p']), await css(page, { after: '最小值 20 磅', text: '段落是版面' }, ['p'])].join(' / ')
  },
  // 开始 → 段前距/段后距 → 自定义：段前 1 行改 12 pt，段后 0.5 行改 6 pt。
  async 'C02-04'(page) {
    const target = { after: '段前 1 行、段后 0.5 行', text: '（以行' }
    await caret(page, target, 0, false)
    await arrow(page, '段前距'); await pick(page, '自定义...')
    await popFill(page, '12', 'pt'); await popOk(page)
    await page.mouse.click(120, 700)
    await caret(page, target, 0, false)
    await arrow(page, '段后距'); await pick(page, '自定义...')
    await popFill(page, '6', 'pt'); await popOk(page)
    return await css(page, target, ['p'])
  },
  // 查找中文版式入口：遍历各功能区标签与段落相关下拉，看是否有标点挤压、中西文自动加空之类的开关。
  async 'C02-09'(page) {
    const found = []
    for (const name of ['开始', '插入', '视图', '工具', '审阅', '公文']) {
      await tab(page, name)
      const text = await page.locator('.px-editor-categorized-toolbar').innerText()
      if (/标点|挤压|中文版式|自动.*空|禁则/.test(text)) found.push(name)
    }
    await tab(page, '开始')
    await caret(page, { after: '标点挤压（文档设置', text: '他说' }, 0, false)
    for (const label of ['段落缩进', '行距', '字间距', '首行缩进']) {
      await arrow(page, label)
      if (/标点|挤压|自动.*空|禁则/.test(await popText(page))) found.push(label)
      await page.mouse.click(120, 700)
      await caret(page, { after: '标点挤压（文档设置', text: '他说' }, 0, false)
    }
    return found.length ? 'entries: ' + found.join(',') : 'no entry for punctuation compression or CJK/Latin auto spacing'
  },
  // 样式只有“段落/一级标题…”节点类型下拉，没有修改样式定义的入口；记录下拉内容。
  async 'C03-01'(page) {
    await caret(page, '继承层级 1：基于', 0, false)
    return 'style list: ' + await styleList(page)
  },
  async 'C03-02'(page) {
    await caret(page, '无样式段落：永和', 0, false)
    return 'style list: ' + await styleList(page)
  },
  // 开始 → 清除（清除格式）：选中带直接格式的标题 1 与继承层级 1 段落。
  async 'C03-05'(page) {
    await select(page, '标题 1 + 直接格式：红色、小三号')
    await tool(page, '清除')
    await select(page, '继承层级 1 + 直接段落格式：居中、取消首行缩进；字体颜色仍来自样式。')
    await tool(page, '清除')
    return [await css(page, '标题 1 + 直接格式', ['color', 'font-size', 'font-family', 'tags']), await css(page, '继承层级 1 + 直接段落格式', ['color', 'font-family', 'p'])].join(' / ')
  },
  // 光标放在“适用范围”末尾回车新增一项，Tab 降级，观察后续编号。
  async 'C04-01'(page) {
    await caret(page, '适用范围', 0, true)
    await page.keyboard.press('End')
    await page.keyboard.press('Enter')
    await page.keyboard.insertText('新增条目')
    await page.keyboard.press('Tab')
    await page.waitForTimeout(800)
    return 'inserted 新增条目 and pressed Tab'
  },
  // 开始 → 编号下拉 → Word 编号设置：一级模板改为“第%1、”，起始值改 3，应用。
  async 'C04-02'(page) {
    await caret(page, '总则', 0, true)
    await arrow(page, '编号')
    await numberField(page, '模板', '第%1、')
    await numberField(page, '起始值', '3')
    await popOk(page, '应用编号设置')
    return 'template 第%1、 start 3 applied'
  },
  // 开始 → 段落类型下拉：把正文段改为二级标题，看是否自动获得标题编号。
  async 'C04-03'(page) {
    await caret(page, '标题之间的正文段落不参与编号。', 0, false)
    await styleList(page)
    await pick(page, '二级标题')
    return await css(page, '标题之间的正文段落', ['tags'])
  },
  // 开始 → 编号下拉 → 重新开始：把“继续编号：应为 4”所在列表改为重新开始于 1。
  async 'C04-04'(page) {
    await caret(page, '继续编号：应为 4', 0, true)
    await arrow(page, '编号')
    await page.locator('.tippy-content').filter({ visible: true }).last().getByText('重新开始', { exact: true }).click()
    await page.waitForTimeout(600)
    if (await page.locator('.tippy-content').filter({ visible: true }).getByText('应用编号设置').count()) await popOk(page, '应用编号设置')
    return 'restart clicked'
  },
  // 无序列表没有符号库；在“编号 → Word 编号设置”把第一级项目符号的模板改为 ◆ 并应用。
  async 'C04-06'(page) {
    await caret(page, '回到第一级', 0, true)
    await arrow(page, '编号')
    await numberField(page, '模板', '◆')
    await popOk(page, '应用编号设置')
    return 'template ◆ applied'
  },
  // 页面设置（右侧工具条齿轮）只有整篇文档一套方向与纸张，没有分节，无法单独改横向节或 B5 节。
  async 'C05-01'(page, afterShot) {
    const values = await pageSetup(page)
    await page.screenshot({ path: afterShot })
    await page.getByRole('button', { name: '取消' }).last().click()
    return { note: 'single document-wide page setup: ' + values, shot: true }
  },
  // 页面设置：上边距改 3.0 cm、左边距改 3.0 cm 并确定；对话框没有装订线。
  async 'C05-02'(page, afterShot) {
    await pageSetup(page)
    // Dialog inputs in order: 纵向, 横向, 页面大小, 宽, 高, 上, 下, 左, 右.
    const top = await page.evaluate(() => [...document.querySelectorAll('input')].findIndex(e => e.value === 'portrait' && e.offsetParent)) + 5
    for (const [offset, value] of [[0, '3.0'], [2, '3.0']]) {
      const input = page.locator('input').nth(top + offset)
      await input.click(); await input.fill(''); await input.pressSequentially(value, { delay: 30 })
    }
    await page.waitForTimeout(400)
    await page.screenshot({ path: afterShot })
    await page.getByRole('button', { name: '确定' }).filter({ visible: true }).last().click()
    await page.waitForTimeout(1000)
    return { note: 'margins after: ' + await pageSetupValues(page), shot: true }
  },
  // 插入功能区没有分节符；页面设置也没有节的概念。
  async 'C05-03'(page) {
    await tab(page, '插入')
    const text = await page.locator('.px-editor-categorized-toolbar').innerText()
    await tab(page, '开始')
    return /分节|分页符/.test(text) ? 'insert tab has a break entry' : 'no section break entry in 插入: ' + text.replace(/\s+/g, ' ').slice(0, 200)
  },
  // 双击页眉进入“页眉 仅支持文字编辑”状态，在首页页眉末尾追加文字后点“完成”；首页不同没有开关。
  async 'C06-01'(page, afterShot) {
    const box = await headerFooter(page, 'header')
    await page.mouse.dblclick(box.x + box.width / 2, box.y + box.height / 2)
    await page.waitForTimeout(800)
    await page.keyboard.press('ControlOrMeta+ArrowRight')
    await page.keyboard.press('End')
    await page.keyboard.insertText('（已修改）')
    await page.waitForTimeout(400)
    await page.screenshot({ path: afterShot })
    await page.locator('[class*=px-hf-done]').filter({ visible: true }).last().click({ force: true })
    await page.waitForTimeout(800)
    return { note: 'header now: ' + await page.locator('.px-hf-header').innerText(), shot: true }
  },
  // 整篇只渲染一个页眉层和一个页脚层（来自最后一节），没有奇偶页之分；记录页脚内容。
  async 'C06-02'(page) {
    const box = await headerFooter(page, 'footer')
    await page.mouse.dblclick(box.x + box.width / 2, box.y + box.height / 2)
    await page.waitForTimeout(800)
    const hint = await page.locator('.px-hf-footer').evaluate(e => e.parentElement.innerText.slice(0, 120))
    await page.keyboard.press('Escape')
    return 'single footer layer: ' + hint.replace(/\s+/g, ' ')
  },
  // 连续视图不分页、不显示页码；查“插入”有无页码/域入口，并进入页脚编辑看提示。
  async 'C06-04'(page) {
    return await insertHas(page, /页码|域|页数/)
  },
  async 'C06-05'(page, afterShot) {
    const note = await insertHas(page, /页码|域|页数/)
    const box = await headerFooter(page, 'footer')
    await page.mouse.dblclick(box.x + box.width / 2, box.y + box.height / 2)
    await page.waitForTimeout(800)
    await page.screenshot({ path: afterShot })
    const hint = await page.locator('.px-hf-footer').evaluate(e => e.parentElement.innerText.slice(0, 60))
    await page.locator('[class*=px-hf-done]').filter({ visible: true }).last().click({ force: true }).catch(() => page.keyboard.press('Escape'))
    return { note: note + ' | footer edit hint: ' + hint.replace(/\s+/g, ' '), shot: true }
  },
  // 表格浮动工具条：在“2 × 2 合并”格内拆分单元格；拖选 D2、E2 两格后合并单元格。
  async 'C07-01'(page) {
    await cells(page, '2 × 2 合并', '2 × 2 合并')
    await tableButton(page, '拆分单元格')
    await cells(page, 'D2', 'E2', '判定：横向与纵向合并')
    await tableButton(page, '合并单元格')
    await caret(page, '判定：横向与纵向合并', 0, false)
    return await tableText(page, 0)
  },
  // 表格浮动工具条：选中“No.”行在下方添加行；再选标题行“切换标题行”两次（关、开）。
  async 'C07-02'(page) {
    const away = '本探针跨 2 页。前两行'
    await cells(page, 'No.', 'No.', away)
    await tableButton(page, '在下方添加行')
    await cells(page, '序号', '状态', away)
    await tableButton(page, '切换标题行')
    const off = await page.evaluate(() => document.querySelectorAll('.ProseMirror table')[1].querySelectorAll('th').length)
    await cells(page, '序号', '状态', away)
    await tableButton(page, '切换标题行')
    const on = await page.evaluate(() => document.querySelectorAll('.ProseMirror table')[1].querySelectorAll('th').length)
    await caret(page, away, 0, false)
    return `th after toggles: ${off} -> ${on}; ` + (await tableText(page, 1)).slice(0, 160)
  },
  // 把鼠标移到第一、二列之间的竖线上向右拖 60 像素改列宽；工具条与右键都没有“根据内容调整”。
  async 'C07-07'(page) {
    await caret(page, '判定：固定列宽与根据内容调整', 0, false)
    const r = await locate(page, { after: '长单词在列内折断。', text: '固定列宽' })
    const edge = await page.evaluate(({ x, y }) => { const td = document.elementFromPoint(x, y).closest('td,th'); const b = td.getBoundingClientRect(); return { x: b.right, y: b.top + b.height / 2, w: b.width } }, { x: r.x1, y: r.y1 })
    await page.mouse.move(edge.x - 6, edge.y); await page.waitForTimeout(300)
    await page.mouse.move(edge.x, edge.y, { steps: 4 }); await page.waitForTimeout(300)
    await page.mouse.down(); await page.mouse.move(edge.x + 60, edge.y, { steps: 10 }); await page.mouse.up()
    await page.waitForTimeout(800)
    const after = await page.evaluate(({ x, y }) => document.elementFromPoint(x, y)?.closest('td,th')?.getBoundingClientRect().width, { x: r.x1, y: r.y1 })
    await cells(page, { after: '长单词在列内折断。', text: '固定列宽' }, { after: '长单词在列内折断。', text: '固定列宽' }, '判定：固定列宽与根据内容调整')
    const menu = await page.locator('.px-editor-bubble-menu').filter({ visible: true }).last().count()
    await caret(page, '判定：固定列宽与根据内容调整', 0, false)
    return `first column width ${Math.round(edge.w)} -> ${Math.round(after)}px; table bubble open=${menu}, no autofit entry`
  },
  // 表格浮动工具条：选中“四边无边框”格，单元格边框选 2px 实线应用、边框位置选所有边框；单元格背景色选浅绿。
  async 'C07-09'(page) {
    const away = '判定：边框冲突与单元格底纹'
    await cells(page, '四边无', '四边无', away)
    await tableButton(page, '单元格边框')
    const pop = page.locator('.tippy-content').filter({ hasText: '边框样式' }).filter({ visible: true }).last()
    await pop.getByText('2px', { exact: true }).click()
    await pop.locator('button').nth(5).click().catch(() => {})
    await pop.getByText('应用', { exact: true }).click()
    await page.waitForTimeout(600)
    await cells(page, '四边无', '四边无', away)
    await tableButton(page, '边框位置')
    await pick(page, '所有边框')
    await cells(page, '四边无', '四边无', away)
    await tableButton(page, '单元格背景色')
    await swatch(page, 'rgb(140, 233, 154)')
    await caret(page, away, 0, false)
    return await page.evaluate(() => { const td = [...document.querySelectorAll('.ProseMirror td')].find(c => c.innerText.includes('四边无')); return td.getAttribute('style') })
  },
  // 选中独占一段的嵌入图片，拖右下角点缩小；图片浮动条“替换图片”换成一张 200×150 橙色 PNG。
  async 'C08-01'(page) {
    const img = page.locator('.ProseMirror img').nth(1)
    await img.scrollIntoViewIfNeeded(); await img.click(); await page.waitForTimeout(600)
    const h = await page.locator('.px-editor__image-resize-handle.se').filter({ visible: true }).last().boundingBox()
    await page.mouse.move(h.x + 6, h.y + 6); await page.mouse.down()
    await page.mouse.move(h.x - 180, h.y - 130, { steps: 12 }); await page.mouse.up(); await page.waitForTimeout(800)
    const size = await img.boundingBox()
    await img.click(); await page.waitForTimeout(600)
    const [chooser] = await Promise.all([page.waitForEvent('filechooser'), page.getByText('替换图片', { exact: true }).filter({ visible: true }).first().click()])
    await chooser.setFiles({ name: 'replace.png', mimeType: 'image/png', buffer: orangePng(200, 150) })
    await page.waitForTimeout(3000)
    return `width ${Math.round(size.width)}px; src ${(await img.getAttribute('src')).split('/').pop()}`
  },
  // 四周型图片 → 图片浮动条“块级图片”（上下型）；再把紧密型浮动图片向右拖动约 350px。
  async 'C08-02'(page) {
    const boxes = page.locator('.ProseMirror .px-editor__image-box')
    const square = page.locator('.ProseMirror p').filter({ hasText: '【四周型】' }).locator('img').first()
    await square.scrollIntoViewIfNeeded(); await square.click(); await page.waitForTimeout(600)
    await page.getByText('块级图片', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
    await page.mouse.click(120, 700)
    const tight = page.locator('.ProseMirror p').filter({ hasText: '【紧密型】' }).locator('img').first()
    const b = await tight.boundingBox()
    await page.mouse.click(b.x + b.width / 2, b.y + b.height / 2); await page.waitForTimeout(500)
    await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await page.mouse.down()
    await page.mouse.move(b.x + b.width / 2 + 350, b.y + b.height / 2 + 30, { steps: 16 }); await page.mouse.up()
    await page.waitForTimeout(1000)
    return `images ${await boxes.count()}; tight image moved to x=${Math.round((await tight.boundingBox()).x)}`
  },
  // 在 1.2.1 节正文后回车输入“新增标题”，样式列表设为二级标题；悬停目录块点“更新目录”。
  async 'C10-01'(page) {
    await caret(page, '三级标题在目录中缩进两级。', 0, true)
    await page.keyboard.press('End'); await page.keyboard.press('Enter'); await page.keyboard.type('新增标题')
    await styleList(page)
    await pick(page, '二级标题')
    // Hover near the TOC's top-left: its entries carry a delete “×” at the right edge.
    const toc = page.locator('.px-editor__toc-block').first()
    await toc.scrollIntoViewIfNeeded(); const b = await toc.boundingBox()
    await page.mouse.move(b.x + 60, b.y + 10); await page.waitForTimeout(800)
    await page.getByText('更新目录', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(1500)
    return (await toc.innerText()).replace(/\s*×\s*/g, ' | ').replace(/\n/g, ' ')
  },
  // 点击“示例文档”超链接 → 编辑，把地址改为 https://example.com/docs-v2；再找插入书签的入口。
  async 'C10-04'(page) {
    const r = await locate(page, { after: '带屏幕提示的超链接：', text: '示例文档' })
    await page.mouse.click((r.x1 + r.x2) / 2, (r.y1 + r.y2) / 2); await page.waitForTimeout(900)
    await page.locator('.px-editor-bubble-menu').filter({ visible: true }).getByText('编辑', { exact: true }).click()
    await page.locator('input[placeholder="请输入链接"]').filter({ visible: true }).fill('https://example.com/docs-v2')
    await page.getByRole('button', { name: '确定' }).filter({ visible: true }).last().click(); await page.waitForTimeout(800)
    const hasBookmark = await insertHas(page, /书签/)
    return `href ${await page.locator('.ProseMirror a').filter({ hasText: '示例文档' }).getAttribute('href')}; bookmark entry: ${hasBookmark}`
  },
  // 找插入脚注的入口；导入后的脚注引用数量。
  async 'C11-01'(page) {
    const refs = await page.evaluate(() => document.querySelectorAll('.ProseMirror sup, .ProseMirror [class*=footnote]').length)
    await tab(page, '插入'); await page.waitForTimeout(600)
    const text = await page.locator('.px-editor-categorized-toolbar').innerText()
    return { note: `footnote refs in editor: ${refs}; 插入 tab has 脚注: ${/脚注/.test(text)}`, shot: false }
  },
  // 点击插入修订“周四”→ 接受；点击删除修订“周二”→ 拒绝。
  async 'C12-01'(page) {
    const ins = page.locator('ins.px-track-changes-insertion').filter({ hasText: '周四' }).first()
    await ins.scrollIntoViewIfNeeded(); await ins.click(); await ins.hover(); await page.waitForTimeout(900)
    await page.locator('.px-track-changes-popup').filter({ visible: true }).getByText('接受', { exact: true }).click(); await page.waitForTimeout(800)
    const del = page.locator('del.px-track-changes-deletion').filter({ hasText: '周二' }).first()
    await del.click(); await del.hover(); await page.waitForTimeout(900)
    await page.locator('.px-track-changes-popup').filter({ visible: true }).getByText('拒绝', { exact: true }).click(); await page.waitForTimeout(800)
    return await page.locator('.ProseMirror p').filter({ hasText: '会议定于' }).first().innerText()
  },
  // 打开右侧评论列表，点击批注高亮，找回复与“已解决”入口。
  async 'C12-05'(page) {
    await page.mouse.click(1558, 426); await page.waitForTimeout(1500)
    const list = await page.getByText('评论列表').first().locator('..').innerText().catch(() => '')
    await page.mouse.click(1566, 92); await page.waitForTimeout(500)
    const mark = page.locator('.px-editor__comment').first()
    await mark.click(); await page.waitForTimeout(1200)
    return `comment marks ${await page.locator('.px-editor__comment').count()}; list: ${list.replace(/\s+/g, ' ')}`
  },

  // 开始 → 字间距选 -1pt（紧缩 1 磅）；字符缩放下拉选 150%。
  async 'C01-06'(page) {
    await select(page, { after: '加宽 3 磅：', text: '永和九年，岁在癸丑。The quick brown fox 0123456789.' })
    await tool(page, '字间距'); await pick(page, '-1pt')
    await select(page, { after: '缩放 200%：', text: '缩放文字 Scale' })
    await arrow(page, '字符缩放'); await pick(page, '150%')
    return [await css(page, { after: '加宽 3 磅：', text: '永和' }, ['letter-spacing']), await css(page, { after: '缩放 200%：', text: '缩放' }, ['transform'])].join(' / ')
  },
  // 着重号不显示；下划线、大小写、文字颜色下拉里也没有着重号。
  async 'C01-09'(page) {
    await select(page, { after: '着重号（点）：', text: '着重号加在每个汉字下方' })
    const found = []
    for (const label of ['下划线', '大小写']) { await arrow(page, label); found.push(label + ': ' + await popText(page)); await page.keyboard.press('Escape') }
    return 'emphasis marks not displayed; ' + found.join(' | ')
  },
  // 没有制表位入口（段落面板、右键都没有）；自定义制表位本身也未生效。
  async 'C02-05'(page) {
    await caret(page, '金额', 0, false)
    await arrow(page, '段落缩进')
    return 'no tab stop entry; 段落缩进: ' + await popText(page)
  },
  // 开始 → 段落边框：红色边框段改为虚线、蓝色（#1677ff）、所有边框；段落底纹没有入口。
  async 'C02-06'(page) {
    const open = async () => { await caret(page, '红色边框段落。', 0, false); await arrow(page, '段落边框'); return page.locator('.tippy-content').filter({ hasText: '边框样式' }).filter({ visible: true }).last() }
    await (await open()).locator('.px-editor-button').nth(1).click(); await page.waitForTimeout(400)
    await (await open()).locator('button[title="#1677ff"]').click(); await page.waitForTimeout(400)
    await open(); await pick(page, '所有边框')
    return page.evaluate(() => [...document.querySelectorAll('.ProseMirror p')].find(p => p.innerText.includes('红色边框段落')).getAttribute('style'))
  },
  'C02-07': missing('连续视图不分页，段前分页、孤行控制、与下段同页、段中不分页都无从体现，段落面板也没有这些开关'),
  // 段落类型下拉把“大纲 2 级：适用范围”改为一级标题，左侧“大纲”导航随之把它升为第一级。
  async 'C02-10'(page) {
    await page.getByText('大纲', { exact: true }).first().click(); await page.waitForTimeout(800)
    await caret(page, '大纲 2 级：适用范围', 0, false)
    const b = await page.locator('.px-editor-categorized-toolbar .px-editor-button').filter({ hasText: '二级标题' }).filter({ visible: true }).first().boundingBox()
    await page.mouse.click(b.x + b.width + 18, b.y + b.height / 2); await page.waitForTimeout(700)
    await pick(page, '一级标题')
    return css(page, '大纲 2 级：适用范围', ['tags'])
  },
  // Word 编号设置面板只有起始值、格式、模板、对齐、后缀与位置，没有“正规形式编号”开关。
  async 'C04-05'(page) {
    await caret(page, '第二级：应显示 1.1', 0, true)
    await arrow(page, '编号')
    return 'numbering panel: ' + await popText(page)
  },
  // 分栏不显示；插入 → 分栏只会插入新的分栏布局块（已撤销），不能改本节栏数、分隔线或插分栏符。
  async 'C05-04'(page) {
    await caret(page, '【两栏】分栏', 0, false)
    await tab(page, '插入'); await tool(page, '分栏')
    const choices = await popText(page)
    await page.keyboard.press('Escape'); await tab(page, '开始')
    return 'columns not displayed; 插入 → 分栏 offers ' + choices
  },
  // 页面设置对话框只有方向、纸张与页边距，没有文档网格。
  async 'C05-05'(page, afterShot) {
    await page.mouse.click(120, 700)
    await page.mouse.move(1558, 546); await page.waitForTimeout(300); await page.mouse.click(1558, 546)
    await page.getByText('页边距', { exact: true }).first().waitFor({ timeout: 10000 })
    await page.screenshot({ path: afterShot })
    const text = await page.locator('[role=dialog]').filter({ visible: true }).last().innerText()
    await page.getByRole('button', { name: '取消' }).filter({ visible: true }).last().click()
    return { note: 'page setup: ' + text.replace(/\s+/g, ' '), shot: true }
  },
  // 导入的水印不显示；页面设置 → 水印设置的“启用水印”为关闭，不认导入的水印。
  async 'C05-09'(page, afterShot) {
    await page.mouse.click(120, 700)
    await page.mouse.move(1558, 546); await page.waitForTimeout(300); await page.mouse.click(1558, 546)
    await page.getByText('水印设置', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(800)
    await page.screenshot({ path: afterShot })
    await page.getByRole('button', { name: '取消' }).filter({ visible: true }).last().click()
    return { note: 'imported watermarks not displayed; watermark switch off', shot: true }
  },
  'C06-03': missing('连续视图只有一个页眉层和页脚层，第一、二节页眉页脚都不显示，也没有链接到前一节的开关'),
  'C06-06': missing('页眉中的图片、表格与浮动对象都不显示，页眉只能编辑文字'),
  // 本节页眉不显示；双击页脚只进入“仅支持文字编辑”，没有边框线与距边界距离的设置。
  async 'C06-07'(page, afterShot) {
    const box = await page.locator('.px-hf-footer').first().boundingBox()
    await page.mouse.dblclick(810, box.y + box.height / 2); await page.waitForTimeout(1000)
    await page.screenshot({ path: afterShot })
    const hint = await page.evaluate(() => document.body.innerText.match(/仅支持[^\n]*/)?.[0])
    await page.locator('[class*=px-hf-done]').filter({ visible: true }).last().click({ force: true }).catch(() => {})
    return { note: 'footer edit: ' + hint, shot: true }
  },
  'C07-05': missing('斜线表头的两条斜线都不显示，表格浮动工具条也没有斜线入口'),
  // 表格浮动工具条 → 垂直对齐：“顶端对齐”格改为底端对齐；单元格边距与文字方向没有入口。
  async 'C07-06'(page) {
    await oneCell(page, '顶端对齐', '垂直居中', '表格级单元格边距')
    await tableButton(page, '垂直对齐')
    await page.locator('.tippy-content').filter({ visible: true }).last().locator('button, [class*=button]').nth(2).click(); await page.waitForTimeout(700)
    return page.evaluate(() => [...document.querySelectorAll('.ProseMirror td')].find(c => c.innerText.includes('顶端对齐')).style.verticalAlign)
  },
  // 表格浮动工具条、拖动手柄与右键都没有表格对齐或缩进；开始 → 文字对齐只改单元格文字。
  async 'C07-10'(page) {
    await cells(page, { after: '居中：', text: '居中' }, { after: '居中：', text: 'B2' }, '判定：表格对齐与缩进')
    return 'no table alignment/indent entry in the table bubble'
  },
  // 选中 1-3 与 2-2 两格 → 在右侧添加列；没有删除单个单元格的入口（只有删除行、删除列）。
  async 'C07-11'(page) {
    const index = await page.evaluate(() => [...document.querySelectorAll('.ProseMirror table')].findIndex(t => t.innerText.startsWith('1-1')))
    await cells(page, '1-3', '2-2', '网格 6 列')
    await tableButton(page, '在右侧添加列')
    await caret(page, '网格 6 列', 0, false)
    return tableText(page, index)
  },
  // 在矩形“纯色填充”文字末尾输入；选中形状只出现控制点，没有填充或线条入口。
  async 'C08-05'(page) {
    await caret(page, '纯色填充', 0, true)
    await page.keyboard.insertText('（已编辑）'); await page.waitForTimeout(600)
    return page.evaluate(() => document.querySelector('.ProseMirror').textContent.match(/纯色填充.{0,6}/)?.[0])
  },
  // 在链接文本框首句后输入文字；选中文本框只有控制点，右键也没有边框入口。
  async 'C08-08'(page) {
    await caret(page, '链接文本框的文字从这里开始', 0, true)
    await page.keyboard.insertText('（已编辑）'); await page.waitForTimeout(600)
    return page.evaluate(() => document.querySelector('.ProseMirror').textContent.match(/从这里开始.{0,6}/)?.[0])
  },
  'C08-12': missing('VML 矩形文本框、渐变椭圆、三角形、浮动圆角矩形与箭头都不显示，只剩文本框文字'),
  'C09-01': missing('柱形图与条形图都不显示，只剩说明文字'),
  'C09-02': missing('折线图与组合图都不显示'),
  'C09-03': missing('饼图与圆环图都不显示'),
  // 题注为静态文字；插入功能区没有题注入口（“引用”是引用块）。
  async 'C10-02'(page) {
    return 'caption is static text; 插入: ' + (await page.evaluate(() => [...document.querySelectorAll('.px-editor-toolbar-tab')].map(t => t.innerText).join(',')))
  },
  'C10-03': async () => 'cross references are static text; no cross-reference entry',
  'C11-02': missing('长脚注及引用标记都不显示'),
  'C11-03': missing('尾注及引用标记都不显示，也没有插入尾注的入口'),
  // 格式修订直接显示为已接受的格式，点击没有修订弹窗。
  async 'C12-02'(page) {
    const r = await locate(page, '这几个字改为加粗')
    await page.mouse.click((r.x1 + r.x2) / 2, r.y1); await page.waitForTimeout(900)
    return 'format revision popup shown: ' + await page.locator('.px-track-changes-popup').filter({ visible: true }).count()
  },
  // 修订不按作者区分、弹窗不显示作者，只能逐条接受：接受审阅者甲的插入“第一阶段”。
  async 'C12-06'(page) {
    const ins = page.locator('ins.px-track-changes-insertion').filter({ hasText: '第一阶段' }).first()
    await ins.scrollIntoViewIfNeeded(); await ins.click(); await ins.hover(); await page.waitForTimeout(900)
    await page.locator('.px-track-changes-popup').filter({ visible: true }).getByText('接受', { exact: true }).click(); await page.waitForTimeout(800)
    return page.evaluate(() => [...document.querySelectorAll('.ProseMirror ins, .ProseMirror del')].filter(e => e.closest('p')?.innerText.includes('方案')).map(e => e.tagName + ':' + e.dataset.author).join(','))
  },
  // 双击公式打开 LaTeX 公式编辑器，改源码后“插入公式”。
  async 'C13-01'(page) { return formula(page, 0, 'E=M{c}^{2}') },
  async 'C13-02'(page) {
    const a = await formula(page, 6, '\\displaystyle {a}^{2}+{b}^{2}={d}^{2}')
    await select(page, '(1)'); await page.keyboard.insertText('(3)')
    return a
  },
  async 'C13-03'(page) {
    return [await formula(page, 9, '\\displaystyle \\frac{x+2}{x-1}+\\frac{\\frac{1}{2}}{3}'), await formula(page, 10, '\\displaystyle \\sqrt[4]{x+y}+\\sqrt[3]{27}=\\sqrt{{a}^{2}+{b}^{2}}')].join(' / ')
  },
  async 'C13-04'(page) {
    return [await formula(page, 12, '\\displaystyle A=\\begin{bmatrix}1&0&2\\\\-1&3&1\\\\4&5&0\\end{bmatrix}'), await formula(page, 13, '\\displaystyle f(x)=\\begin{cases}x, & x>0\\\\0, & x=0\\\\-x, & x<0\\end{cases}')].join(' / ')
  },
  async 'C13-05'(page) { return formula(page, 14, '\\displaystyle \\int_{0}^{2} {x}^{2}dx=\\frac{8}{3}') },
  'C13-06': missing('旧式公式对象的预览图不显示'),
  // 拼音指南已展开成行内文字：把“zhǎng”改成“cháng”并设六号，只是改普通文字。
  async 'C14-01'(page) {
    await select(page, 'zhǎng'); await page.keyboard.insertText('cháng')
    await select(page, 'cháng'); await fontSize(page, '六号 (7.5)')
    return css(page, 'cháng', ['font-size', 'tags'])
  },
  // 内容控件已展平为普通文字：点击复选框、下拉项与日期都没有反应，只能在纯文本处打字。
  async 'C15-01'(page) {
    for (const text of ['☐', '选项二', '2026年3月15日']) { const r = await locate(page, text); await page.mouse.click((r.x1 + r.x2) / 2, r.y1); await page.waitForTimeout(700) }
    const pops = await popText(page)
    await caret(page, '纯文本控件内容', 0, true); await page.keyboard.insertText('（已输入）')
    return 'popovers: ' + JSON.stringify(pops)
  },
}

/**
 * Build a solid orange RGB PNG used as the replacement picture.
 * @param {number} w Width in pixels.
 * @param {number} h Height in pixels.
 * @returns {Buffer} PNG bytes.
 */
function orangePng(w, h) {
  const row = Buffer.concat([Buffer.from([0]), Buffer.alloc(w * 3).map((_, i) => [230, 120, 30][i % 3])])
  const raw = Buffer.concat(Array.from({ length: h }, () => row))
  const chunk = (type, data) => {
    const body = Buffer.concat([Buffer.from(type), data])
    const len = Buffer.alloc(4); len.writeUInt32BE(data.length)
    const crc = Buffer.alloc(4); crc.writeUInt32BE(crc32(body))
    return Buffer.concat([len, body, crc])
  }
  const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(w, 0); ihdr.writeUInt32BE(h, 4); ihdr.set([8, 2, 0, 0, 0], 8)
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', ihdr), chunk('IDAT', deflateSync(raw)), chunk('IEND', Buffer.alloc(0))])
}

/**
 * CRC-32 of a buffer, as PNG chunks require.
 * @param {Buffer} buf Input bytes.
 * @returns {number} Unsigned CRC.
 */
function crc32(buf) {
  let c = ~0
  for (const b of buf) { c ^= b; for (let k = 0; k < 8; k++) c = (c >>> 1) ^ (0xedb88320 & -(c & 1)) }
  return ~c >>> 0
}

/** Table helpers, exported for interactive re-runs of single steps. */
export const helpers = { tableButton, cells, tableText }
