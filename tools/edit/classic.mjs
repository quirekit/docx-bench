// 编辑维度：QuireKit Classic 的探针编辑测试（规程见 tools/edit/PROTOCOL.zh-CN.md）。
//
// 用法：
//   node tools/edit/classic.mjs <quirekit-repo> <日期> [C01 C02 ...]
//   例：node tools/edit/classic.mjs ~/develop/ai/quirekit 2026-12-05 C01 C02
// 不给类别时跑 C01–C16 全部。Classic 开发服务器地址取 CLASSIC_URL，默认 http://127.0.0.1:5173/。
//
// 每个探针文档：经“菜单 → 导入 → Word 文档”打开，逐个探针在它自己的那一页上经界面操作
// （功能区、格式面板、对话框、右键菜单、快捷键、鼠标），前后各截一张图存到
// results/<日期>/classic/<文件>/edit/<探针>-before.png / -after.png；全部做完后经
// “菜单 → 导出 → Word 文档”导出 export-ops.docx。window.classicEditor 只用来读文档状态做定位与核对，
// 不用来修改文档。等级与说明写在每个探针的 grade/note 里（人工观察后定），核对结果写进 checks.json，
// 最后汇总成 results/<日期>/edit/classic.csv。
//
// 本模块也可被交互调试脚本 import：导出 makeHelpers、PROBES、runFile。
import { createRequire } from 'node:module'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { basename, dirname, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const DOCX = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
const BENCH = resolve(dirname(fileURLToPath(import.meta.url)), '../..')

/**
 * 构造在 Classic 页面上操作与读取状态的辅助函数。
 * @param {import('@playwright/test').Page} page Classic 页面。
 * @returns {object} 辅助函数集合。
 */
export function makeHelpers(page) {
  const h = { page }
  /**
   * 在页面里读取编辑器状态（只读）。
   * @param {Function} fn 页面内执行的函数。
   * @param {unknown} arg 参数。
   * @returns {Promise<any>} 结果。
   */
  h.ev = (fn, arg) => page.evaluate(fn, arg)
  /**
   * 查找文本在文档中的位置（只读定位）。
   * @param {string} text 要找的文本。
   * @param {number} nth 第几处，从 0 起。
   * @param {number} after 只在此位置之后查找。
   * @returns {Promise<{from:number,to:number}|null>} 位置。
   */
  h.find = (text, nth = 0, after = 0) => page.evaluate(([text, nth, after]) => {
    const doc = window.classicEditor.editorValue.state.pm.doc
    const hits = []
    doc.descendants((node, pos) => {
      if (!node.isTextblock) return true
      const map = []; let t = ''
      node.forEach((c, o) => { if (c.isText) { for (let i = 0; i < c.text.length; i++) map.push(pos + 1 + o + i); t += c.text } else { map.push(pos + 1 + o); t += '￼' } })
      let i = -1
      while ((i = t.indexOf(text, i + 1)) >= 0) if (map[i] >= after) hits.push({ from: map[i], to: map[i + text.length - 1] + 1 })
      return false
    })
    return hits[nth] ?? null
  }, [text, nth, after])
  /**
   * 文档位置的视口坐标（只读）。
   * @param {number} pos 文档位置。
   * @returns {Promise<{left:number,right:number,top:number,bottom:number}>} 坐标。
   */
  h.coords = pos => page.evaluate(pos => window.classicEditor.editorValue.view.coordsAtPos(pos), pos)
  /**
   * 用鼠标滚轮把文档位置滚到视口内。
   * @param {number} pos 文档位置。
   * @param {number} y 期望的视口纵坐标。
   * @returns {Promise<object>} 滚动后的坐标。
   */
  h.reveal = async (pos, y = 600) => {
    let c
    for (let k = 0; k < 10; k++) {
      c = await h.coords(pos)
      if (c.top > 180 && c.bottom < 1150 && Math.abs(c.top - y) < 300) break
      await page.mouse.move(1300, 700)
      await page.mouse.wheel(0, c.top - y)
      await page.waitForTimeout(600)
    }
    return c
  }
  /**
   * 当前选区（只读）。
   * @returns {Promise<[number, number, string, string]>} from、to、类型与选中文字。
   */
  h.sel = () => page.evaluate(() => {
    const st = window.classicEditor.editorValue.state.pm, s = st.selection
    return [s.from, s.to, s.constructor.name, st.doc.textBetween(s.from, s.to, '|').slice(0, 60)]
  })
  /**
   * 鼠标点击把光标放到文档位置。
   * @param {number} pos 文档位置。
   * @returns {Promise<Array>} 选区。
   */
  h.caret = async pos => {
    await h.reveal(pos)
    const c = await h.coords(pos)
    await page.mouse.click(c.left + 0.3, (c.top + c.bottom) / 2)
    await page.waitForTimeout(350)
    return h.sel()
  }
  /**
   * 鼠标拖动选中一段文档范围（先单击落点，再逐步拖动）。
   * @param {number} from 起点。
   * @param {number} to 终点。
   * @returns {Promise<Array>} 选区。
   */
  h.select = async (from, to) => {
    await h.reveal(from)
    const a = await h.coords(from), b = await h.coords(to)
    const ya = (a.top + a.bottom) / 2, yb = (b.top + b.bottom) / 2
    await page.mouse.click(a.left + 0.5, ya)
    await page.waitForTimeout(700)
    await page.mouse.move(a.left + 0.5, ya)
    await page.mouse.down()
    await page.waitForTimeout(80)
    for (let i = 1; i <= 12; i++) {
      await page.mouse.move(a.left + (b.left - a.left) * i / 12, ya + (yb - ya) * i / 12)
      await page.waitForTimeout(25)
    }
    await page.mouse.up()
    await page.waitForTimeout(300)
    return h.sel()
  }
  /**
   * 查找并用鼠标选中一段文字。
   * @param {string} text 文字。
   * @param {number} nth 第几处。
   * @param {number} after 只在此位置之后查找。
   * @returns {Promise<Array|string>} 选区，找不到时返回说明。
   */
  h.selText = async (text, nth = 0, after = 0) => {
    const r = await h.find(text, nth, after)
    if (!r) throw new Error('找不到文字：' + text)
    return h.select(r.from, r.to)
  }
  /**
   * 位置处文字的标记与所在段落属性（只读核对）。
   * @param {number} pos 文档位置。
   * @returns {Promise<object>} 标记与段落属性。
   */
  h.marks = pos => page.evaluate(pos => {
    const st = window.classicEditor.editorValue.state.pm, $p = st.doc.resolve(pos), n = $p.nodeAfter || $p.nodeBefore
    return { text: n?.text?.slice(0, 20), marks: n ? Object.fromEntries(n.marks.map(m => [m.type.name, m.attrs])) : {}, para: $p.parent.type.name, attrs: $p.parent.attrs }
  }, pos)
  /**
   * 文字所在处的标记（只读核对）。
   * @param {string} text 文字。
   * @param {number} nth 第几处。
   * @param {number} after 只在此位置之后查找。
   * @returns {Promise<object>} 非空的标记属性。
   */
  h.marksOf = async (text, nth = 0, after = 0) => {
    const r = await h.find(text, nth, after)
    if (!r) return null
    const m = (await h.marks(r.from + 1)).marks
    // 只留非空属性，便于核对
    return Object.fromEntries(Object.entries(m).map(([k, a]) => [k, a && Object.fromEntries(Object.entries(a).filter(([, v]) => v != null && v !== false))]))
  }
  /**
   * 切换功能区选项卡。
   * @param {string} name 选项卡名。
   * @returns {Promise<void>}
   */
  h.tab = async name => { await page.getByRole('tab', { name, exact: true }).first().click(); await page.waitForTimeout(300) }
  /**
   * 按无障碍名称取可见按钮。
   * @param {string} label aria-label。
   * @returns {import('@playwright/test').Locator} 按钮。
   */
  h.btn = label => page.locator(`.qk-classic-editor button[aria-label="${label}"]:visible`).first()
  /**
   * 打开菜单项（主菜单 → 分组 → 叶子）。
   * @param {string} group 分组。
   * @param {RegExp} leaf 叶子。
   * @returns {Promise<import('@playwright/test').Locator>} 叶子菜单项。
   */
  h.menu = async (group, leaf) => {
    await page.getByRole('button', { name: '菜单', exact: true }).click()
    await page.getByRole('menuitem', { name: group, exact: true }).hover()
    return page.getByRole('menuitem', { name: leaf })
  }
  /**
   * 列出可见的对话框、菜单与弹层文字，用于找入口。
   * @returns {Promise<string[]>} 文字。
   */
  h.visible = () => page.evaluate(() => [...document.querySelectorAll('[role=dialog],[role=menu],[role=listbox],[data-qk-popover],.qk-popover')]
    .filter(e => e.getClientRects().length).map(e => (e.getAttribute('aria-label') || '') + ' :: ' + e.innerText.replace(/\s+/g, ' ').slice(0, 800)))
  /**
   * 打开“格式设置”面板的某个分页。
   * @param {string} tab 文本、段落、边框与底纹等。
   * @returns {Promise<import('@playwright/test').Locator>} 面板主体。
   */
  h.inspector = async tab => {
    const body = page.locator('.qk-inspector__body')
    if (!(await body.isVisible().catch(() => false))) { await h.tab('开始'); await h.btn('格式设置').click(); await page.waitForTimeout(500) }
    if (tab) { await page.getByRole('tab', { name: tab, exact: true }).last().click(); await page.waitForTimeout(400) }
    return body
  }
  /**
   * 关闭格式面板。
   * @returns {Promise<void>}
   */
  h.closeInspector = async () => {
    const close = page.locator('.qk-classic-editor__sidebar--right button[aria-label="关闭"]:visible').last()
    if (await close.count()) await close.click()
  }
  /**
   * 按 Escape 关闭弹层。
   * @returns {Promise<void>}
   */
  h.esc = async () => { await page.keyboard.press('Escape'); await page.waitForTimeout(200) }
  /**
   * 文档总页数。
   * @returns {Promise<number>} 页数。
   */
  h.pages = () => page.evaluate(() => document.querySelectorAll('[data-qk-page-placeholder]').length)
  /**
   * 段落属性（只读核对）。
   * @param {string} text 段落内文字。
   * @param {number} nth 第几处。
   * @returns {Promise<object>} 段落属性。
   */
  h.paraOf = async (text, nth = 0) => { const r = await h.find(text, nth); return r ? (await h.marks(r.from)).attrs : null }
  /**
   * 在可输入的下拉框里输入文字，再点选匹配项或按回车。
   * @param {import('@playwright/test').Locator} input 输入框。
   * @param {string} text 要输入的文字。
   * @param {string|RegExp} [option] 要点选的选项文字；省略时按回车。
   * @returns {Promise<string>} 输入框最终的值。
   */
  h.combo = async (input, text, option) => {
    await input.click()
    await page.keyboard.press('Meta+a')
    await page.keyboard.type(text)
    await page.waitForTimeout(500)
    if (option) await h.option(option)
    else await page.keyboard.press('Enter')
    await page.waitForTimeout(500)
    return input.inputValue().catch(() => '')
  }
  /**
   * 点选可见的选项或菜单项（按 aria-label 或文字精确匹配）。
   * @param {string|RegExp} name 名称。
   * @returns {Promise<void>}
   */
  h.option = async name => {
    const items = page.locator('[role=option]:visible,[role=menuitem]:visible,[role=menuitemradio]:visible,[role=menuitemcheckbox]:visible')
    const n = await items.count()
    for (let i = n - 1; i >= 0; i--) {
      const it = items.nth(i)
      const label = (await it.getAttribute('aria-label')) || (await it.innerText()).trim()
      if (typeof name === 'string' ? label === name : name.test(label)) { await it.click(); await page.waitForTimeout(400); return }
    }
    throw new Error('找不到选项：' + name)
  }
  /**
   * 打开颜色选择器并点选色块。
   * @param {import('@playwright/test').Locator} trigger 颜色按钮。
   * @param {string} hex 色块 aria-label，例如 #46A758；或“自动”。
   * @returns {Promise<void>}
   */
  h.pickColor = async (trigger, hex) => {
    await trigger.click()
    await page.waitForTimeout(400)
    const content = page.locator('[data-scope=color-picker][data-part=content]:visible').last()
    if (hex.startsWith('#')) await content.locator(`button[aria-label="${hex}"]`).first().click()
    else await content.getByRole('button', { name: hex }).first().click()
    await page.waitForTimeout(400)
    await h.esc()
  }
  /**
   * 在数值框里输入数值并回车。
   * @param {import('@playwright/test').Locator} input 数值框。
   * @param {string|number} value 数值。
   * @param {string} key 输入后按的键；对话框里用 Tab，免得回车提交对话框。
   * @returns {Promise<void>}
   */
  h.fill = async (input, value, key = 'Enter') => {
    await input.click()
    await page.keyboard.press('Meta+a')
    await page.keyboard.type(String(value))
    await page.keyboard.press(key)
    await page.waitForTimeout(500)
  }
  /**
   * 右键文档位置打开上下文菜单。
   * @param {number} pos 文档位置。
   * @returns {Promise<string[]>} 可见菜单文字。
   */
  h.context = async pos => {
    await h.reveal(pos)
    const c = await h.coords(pos)
    await page.mouse.click(c.left + 1, (c.top + c.bottom) / 2, { button: 'right' })
    await page.waitForTimeout(500)
    return h.visible()
  }
  return h
}

/**
 * 等待分页稳定。
 * @param {import('@playwright/test').Page} page Classic 页面。
 * @returns {Promise<number>} 页数。
 */
export async function settle(page) {
  await page.evaluate(() => document.fonts.ready)
  await page.waitForFunction(() => {
    const sheets = [...document.querySelectorAll('[data-qk-page-placeholder]')]
    const key = sheets.map(s => s.style.width + 'x' + s.style.height).join('|')
    const now = performance.now()
    if (window.benchKey !== key || now - (window.benchPoll ?? now) > 1000) { window.benchKey = key; window.benchTime = now }
    window.benchPoll = now
    return sheets.length > 0 && now - window.benchTime > 3000
  }, null, { timeout: 300000, polling: 250 })
  return page.evaluate(() => document.querySelectorAll('[data-qk-page-placeholder]').length)
}

/**
 * 经“菜单 → 导入 → Word 文档”打开探针文档。
 * @param {object} h 辅助函数。
 * @param {string} file DOCX 路径。
 * @returns {Promise<number>} 页数。
 */
export async function importDocx(h, file) {
  await h.esc(); await h.esc()
  const item = await h.menu('导入', /^Word 文档/)
  const [chooser] = await Promise.all([h.page.waitForEvent('filechooser'), item.click()])
  await chooser.setFiles({ name: basename(file), mimeType: DOCX, buffer: await readFile(file) })
  await h.page.waitForTimeout(1500)
  return settle(h.page)
}

/**
 * 经“菜单 → 导出 → Word 文档”导出。
 * @param {object} h 辅助函数。
 * @param {string} target 输出路径。
 * @returns {Promise<string>} ok 或错误。
 */
export async function exportDocx(h, target) {
  try {
    await h.esc()
    const item = await h.menu('导出', /^Word 文档/)
    const [download] = await Promise.all([h.page.waitForEvent('download', { timeout: 120000 }), item.click()])
    await download.saveAs(target)
    return 'ok'
  } catch (error) {
    await h.esc()
    return String(error.message).slice(0, 200)
  }
}

/**
 * 把探针标题滚到视口上方。
 * @param {object} h 辅助函数。
 * @param {string} id 探针编号。
 * @returns {Promise<number>} 标题位置。
 */
export async function gotoProbe(h, id) {
  const r = await h.find(id + ' ')
  if (!r) throw new Error('找不到探针标题 ' + id)
  await h.reveal(r.from, 260)
  return r.from
}

/** 探针操作表：键为探针编号，值为 { run(h), grade, note }。run 经界面操作并返回核对数据。 */
export const PROBES = {}

/**
 * 跑一个探针文档的全部探针并导出。
 * @param {object} h 辅助函数。
 * @param {string} file DOCX 路径。
 * @param {string} outDir 该文件的 edit 输出目录。
 * @param {string[]} [only] 只跑这些探针。
 * @returns {Promise<object>} 每个探针的核对结果与导出状态。
 */
export async function runFile(h, file, outDir, only) {
  await mkdir(outDir, { recursive: true })
  const cat = basename(file).slice(0, 3)
  const ids = Object.keys(PROBES).filter(id => id.startsWith(cat) && (!only || only.includes(id)))
  let result
  // 开发服务器热更新会整页重载并丢掉导入的文档；检测到重载就从头重跑这个文件。
  for (let attempt = 1; attempt <= 4; attempt++) {
    await importDocx(h, file)
    await h.page.evaluate(() => { window.benchLoaded = true })
    result = { file: basename(file), attempt, probes: {} }
    let reloaded = false
    for (const id of ids) {
      try {
        await h.esc()
        await gotoProbe(h, id)
        await h.page.waitForTimeout(400)
        await h.page.screenshot({ path: join(outDir, `${id}-before.png`) })
        const checks = await PROBES[id].run(h)
        await h.page.waitForTimeout(500)
        await h.page.screenshot({ path: join(outDir, `${id}-after.png`) })
        result.probes[id] = { checks }
      } catch (error) {
        await h.page.screenshot({ path: join(outDir, `${id}-after.png`) }).catch(() => {})
        result.probes[id] = { error: String(error.message).slice(0, 300) }
      }
      await h.esc()
      if (!(await h.page.evaluate(() => window.benchLoaded === true).catch(() => false))) { reloaded = true; break }
    }
    if (reloaded) { await h.page.locator('.qk-classic-editor').waitFor({ timeout: 60000 }); continue }
    result.export = only ? 'skipped' : await exportDocx(h, join(outDir, 'export-ops.docx'))
    break
  }
  await writeFile(join(outDir, 'checks.json'), JSON.stringify(result, null, 2) + '\n')
  return result
}

/**
 * 按 PROBES 中的等级与说明写 CSV（UTF-8 BOM、LF）。
 * @param {string} target CSV 路径。
 * @returns {Promise<number>} 行数。
 */
export async function writeCsv(target) {
  const q = s => /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s
  const rows = Object.entries(PROBES).filter(([, p]) => p.grade).map(([id, p]) => [id, 'classic', p.grade, p.note].map(q).join(','))
  await mkdir(dirname(target), { recursive: true })
  await writeFile(target, '﻿探针,产品,编辑,说明\n' + rows.join('\n') + '\n')
  return rows.length
}

// PROBES-BEGIN
// ---- C01 字符格式 ----
{
  const P = PROBES
  const SENT = '永和九年，岁在癸丑。The quick brown fox 0123456789.'
  /** 在某标签后的整句。 */
  const after = async (h, label) => (await h.find(label)).to
  const ins = h => h.page.locator('.qk-inspector__body')
  P['C01-01'] = { run: async h => {
    const a = await after(h, '宋体 + Times New Roman：')
    await h.selText('永和九年，岁在癸丑。', 0, a)
    let body = await h.inspector('文本')
    const ea = await h.combo(body.getByRole('combobox').nth(0), '黑体')
    await h.selText('The quick brown fox', 0, a)
    body = await h.inspector('文本')
    const latin = await h.combo(body.getByRole('combobox').nth(1), 'Arimo')
    return { ea, latin, cn: await h.marksOf('永和九年', 0, a), en: await h.marksOf('The quick', 0, a) }
  } }
  P['C01-02'] = { run: async h => {
    await h.closeInspector()
    await h.selText('小初 字号文字 Ag')
    const size = h.page.locator('input[role=combobox]:visible').nth(1)
    const v1 = await h.combo(size, '小四', '小四')
    const m1 = await h.marksOf('小初 字号文字')
    const v2 = await h.combo(size, '20')
    return { v1, s1: m1?.textStyle?.fontSize, v2, s2: (await h.marksOf('小初 字号文字'))?.textStyle?.fontSize }
  } }
  P['C01-03'] = { run: async h => {
    const a = await after(h, '单线：')
    await h.selText(SENT, 0, a)
    const body = await h.inspector('文本')
    await body.locator('[role=option][aria-label="波浪线"]').click()
    await h.page.waitForTimeout(400)
    await h.pickColor(body.locator('button[aria-label="线条颜色"]'), '#E5484D')
    return await h.marksOf(SENT, 0, a)
  } }
  P['C01-04'] = { run: async h => {
    const a1 = await after(h, '删除线：'), a2 = await after(h, '双删除线：')
    await h.selText(SENT, 0, a1)
    let body = await h.inspector('文本')
    await body.locator('button[aria-label="双删除线"]').click(); await h.page.waitForTimeout(400)
    const m1 = await h.marksOf(SENT, 0, a1)
    await h.selText(SENT, 0, a2)
    body = await h.inspector('文本')
    await body.locator('button[aria-label="双删除线"]').click(); await h.page.waitForTimeout(400)
    const m2 = await h.marksOf(SENT, 0, a2)
    return { m1, m2 }
  } }
  P['C01-05'] = { run: async h => {
    const r = await h.find('m2')
    await h.select(r.from + 1, r.to)
    const body = await h.inspector('文本')
    await body.locator('button[aria-label="下标"]').click(); await h.page.waitForTimeout(400)
    const m1 = await h.marks(r.from + 1)
    // 判定行与说明文字也含“降低”，以示例句里的“降低 3 磅：”为锚点
    const low = await after(h, '降低 3 磅：')
    await h.selText('降低', 0, low)
    await h.fill((await h.inspector('文本')).locator('input[aria-label="位置"]'), 3)
    const m2 = await h.marksOf('降低', 0, low)
    return { m1: m1.marks, m2: m2?.textStyle?.position }
  } }
  P['C01-06'] = { run: async h => {
    const a = await after(h, '加宽 3 磅：')
    await h.selText(SENT, 0, a)
    await h.fill((await h.inspector('文本')).locator('input[aria-label="字符间距"]'), -1)
    const m1 = await h.marksOf(SENT, 0, a)
    await h.selText('缩放文字 Scale')
    await h.fill((await h.inspector('文本')).locator('input[aria-label="字符缩放"]'), 150)
    return { spacing: m1, scale: (await h.marksOf('缩放文字 Scale'))?.textStyle?.textScale }
  } }
  P['C01-07'] = { run: async h => {
    await h.closeInspector()
    const a = await after(h, '黄色突出显示：')
    await h.selText(SENT, 0, a)
    await h.btn('选择荧光笔').click(); await h.page.waitForTimeout(400)
    await h.page.locator('[data-part=content]:visible button[aria-label="#00FF00"]').first().click(); await h.page.waitForTimeout(400)
    const m1 = await h.marksOf(SENT, 0, a)
    const b = (await h.find('绿色突出显示：')).from
    await h.selText('绿色突出显示：')
    await h.pickColor(h.btn('选择文字背景色'), '#F2D98B')
    return { m1, m2: (await h.marksOf('绿色突出显示', 0))?.textStyle }
  } }
  P['C01-08'] = { run: async h => {
    const a = await after(h, '字符边框：')
    await h.selText(SENT, 0, a)
    const ctx = await h.context((await h.find('quick', 0, a)).from)
    await h.esc()
    await h.tab('开始'); await h.btn('选择段落边框').click(); await h.page.waitForTimeout(400)
    const menu = await h.visible()
    await h.esc()
    const body = await h.inspector('边框与底纹')
    const text = (await body.innerText()).replace(/\s+/g, ' ')
    return { ctx, menu, panel: text.slice(0, 200), border: await h.marksOf(SENT, 0, a) }
  } }
  P['C01-09'] = { run: async h => {
    const a = await after(h, '着重号（逗号）：')
    await h.selText('逗号形着重号', 0, a)
    const body = await h.inspector('文本')
    await body.locator('[aria-label="着重号"]').click(); await h.page.waitForTimeout(300)
    await h.option('圆点')
    return await h.marksOf('逗号形着重号', 0, a)
  } }
  P['C01-10'] = { run: async h => {
    const a = await after(h, '不占位：')
    await h.selText('括号应紧挨在一起', 0, a)
    let body = await h.inspector('文本')
    await body.getByText('隐藏文字', { exact: true }).click(); await h.page.waitForTimeout(400)
    const m1 = await h.marks((await h.find('括号应紧挨', 0, a)).from + 1)
    await h.tab('视图'); await h.btn('显示隐藏文字').click(); await h.page.waitForTimeout(600)
    await h.selText('这是一段隐藏文字', 0, a)
    body = await h.inspector('文本')
    await body.getByText('隐藏文字', { exact: true }).click(); await h.page.waitForTimeout(400)
    const m2 = await h.marksOf('这是一段隐藏文字', 0, a)
    await h.tab('视图'); await h.btn('显示隐藏文字').click(); await h.page.waitForTimeout(600)
    return { m1: m1.marks.textStyle?.hidden, m2 }
  } }
  P['C01-11'] = { run: async h => {
    const a = await after(h, '全部大写：')
    await h.selText('all caps text', 0, a)
    const body = await h.inspector('文本')
    await body.getByText('小型大写字母', { exact: true }).click(); await h.page.waitForTimeout(400)
    return await h.marksOf('all caps text', 0, a)
  } }
  P['C01-12'] = { run: async h => {
    const a = await after(h, '阳文：')
    await h.selText(SENT, 0, a)
    let body = await h.inspector('文本')
    await body.getByText('阴影', { exact: true }).click(); await h.page.waitForTimeout(400)
    const b = await after(h, '空心：')
    await h.selText(SENT, 0, b)
    body = await h.inspector('文本')
    const checked = await body.getByLabel('轮廓', { exact: true }).isChecked().catch(() => null)
    await body.getByText('轮廓', { exact: true }).click(); await h.page.waitForTimeout(400)
    return { shadow: await h.marksOf(SENT, 0, a), outlineWasChecked: checked, outline: await h.marksOf(SENT, 0, b) }
  } }
  P['C01-13'] = { run: async h => {
    await h.closeInspector(); await h.tab('开始')
    const a = await after(h, '主题颜色 强调文字 1：')
    await h.selText('永和九年，岁在癸丑。', 0, a)
    await h.btn('选择字体颜色').click(); await h.page.waitForTimeout(400)
    const palette = await h.visible()
    await h.page.locator('[data-part=content]:visible button[aria-label="#3E63DD"]').first().click(); await h.page.waitForTimeout(400)
    const c = await h.marksOf('永和九年', 0, a)
    const b = await after(h, '主题标题字体：')
    await h.selText('永和九年，岁在癸丑。', 0, b)
    const body = await h.inspector('文本')
    const font = await h.combo(body.getByRole('combobox').nth(0), '宋体', 'Noto 宋体（简体中文）')
    return { palette, color: c?.textStyle?.color, theme: JSON.stringify(c?.textStyle?.litAstTextStylePreservation ?? null).slice(0, 120), font, f: (await h.marksOf('永和九年', 0, b))?.textStyle?.fontFamilyEastAsia }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C01-01', '部分', '开始 → 格式设置 → 文本 可分设中文/西文字体：中文改为“Noto 黑体”（字体列表里没有“黑体”），西文 Arial 不在可选字体中，字体中心添加 Arimo 也失败，西文未能改')
  G('C01-02', '可编辑', '开始 → 字号框先选“小四”再输入 20，字号依次变为 12 磅与 20 磅')
  G('C01-03', '可编辑', '格式设置 → 文本 → 下划线选“波浪线”，线条颜色选红色，显示随之改变')
  G('C01-04', '可编辑', '格式设置 → 文本 → 双删除线按钮：给删除线段加双删除线，再在双删除线段点掉取消')
  G('C01-05', '可编辑', '格式设置 → 文本 → 下标把 m2 的上标改为下标；位置框输入 3 磅把降低文字改为提升 3 磅')
  G('C01-06', '可编辑', '格式设置 → 文本 → 字符间距输入 -1 磅、字符缩放输入 150%，显示随之改变')
  G('C01-07', '可编辑', '开始 → 荧光笔下拉选绿色把黄色突出显示改为绿色；开始 → 文字背景色给一段文字加字符底纹')
  G('C01-08', '仅保留', '字符边框显示正确，但功能区、右键菜单与格式面板都没有字符边框入口（段落边框与“边框与底纹”只作用于段落），加不上也去不掉')
  G('C01-09', '可编辑', '格式设置 → 文本 → 着重号选“圆点”，逗号形着重号改为圆点')
  G('C01-10', '可编辑', '格式设置 → 文本 → 隐藏文字勾选隐藏一段文字；视图 → 显示隐藏文字后选中隐藏文字取消勾选恢复显示')
  G('C01-11', '可编辑', '格式设置 → 文本 → 勾选“小型大写字母”')
  G('C01-12', '可编辑', '格式设置 → 文本 → 文字效果勾选阴影、取消轮廓（空心），显示随之改变')
  G('C01-13', '部分', '字体颜色与字体只能选固定颜色/字体：改成了蓝色与 Noto 宋体，但颜色板和字体列表都没有主题颜色、主题字体，不能改为另一主题色或主题字体')
}
// ---- C02 段落 ----
{
  const P = PROBES
  const ins = h => h.page.locator('.qk-inspector__body')
  /** 段落属性摘要 */
  const pa = async (h, text, nth = 0, after = 0) => { const r = await h.find(text, nth, after); const a = (await h.marks(r.from)).attrs; const w = a.wordParagraph || {}; return JSON.stringify({ align: a.textAlign ?? a.align ?? w.alignment ?? w.justification, ind: w.indentation, sp: w.spacing, pg: w.pagination, ol: w.outlineLevel ?? a.outlineLevel, tabs: w.tabs, frame: w.frame, dc: w.dropCap, border: w.borders, shd: w.shading, ea: w.eastAsianLayout }).slice(0, 600) }
  const sel = async (h, combo, name) => { await ins(h).locator(`[role=combobox][aria-label="${combo}"]`).click(); await h.page.waitForTimeout(300); await h.option(name) }
  P['C02-01'] = { run: async h => {
    const r = await h.find('段落是版面排列', 0, (await h.find('居中 center')).to)
    await h.caret(r.from + 5)
    await h.tab('开始'); await h.btn('分散对齐').click(); await h.page.waitForTimeout(400)
    return await pa(h, '段落是版面排列', 0, r.from - 2)
  } }
  P['C02-02'] = { run: async h => {
    // 判定行也含“首行缩进 2 字符”，以第一个示例的标签为锚点，取它之后的第二段示例
    const a = (await h.find('左缩进 2 字符、右缩进 2 字符')).to
    const r = await h.find('排版引擎', 1, a)
    await h.caret(r.from + 5)
    await h.inspector('段落')
    await sel(h, '特殊格式', '悬挂缩进')
    await h.fill(ins(h).locator('input[aria-label="特殊缩进值"]'), 2)
    await h.fill(ins(h).locator('input[aria-label="文本之前"]'), 3)
    return await pa(h, '排版引擎', 1, a)
  } }
  P['C02-03'] = { run: async h => {
    const a = (await h.find('1.5 倍行距')).to
    let r = await h.find('段落是版面排列', 0, a)
    await h.caret(r.from + 5)
    await h.inspector('段落')
    await sel(h, '行距类型', '固定值')
    await h.fill(ins(h).locator('input[aria-label="行距"]'), 20)
    const b = (await h.find('最小值 20 磅')).to
    r = await h.find('段落是版面排列', 0, b)
    await h.caret(r.from + 5)
    await h.inspector('段落')
    await sel(h, '行距类型', '多倍行距')
    await h.fill(ins(h).locator('input[aria-label="行距"]'), 2)
    return [await pa(h, '段落是版面排列', 0, a), await pa(h, '段落是版面排列', 0, b)]
  } }
  P['C02-04'] = { run: async h => {
    const r = await h.find('段前 1 行、段后 0.5 行')
    await h.caret(r.from + 3)
    await h.inspector('段落')
    await sel(h, '段前 单位', '磅')
    await h.fill(ins(h).locator('input[aria-label="段前"]'), 12)
    await h.fill(ins(h).locator('input[aria-label="段后"]'), 1)
    return await pa(h, '段前 1 行、段后 0.5 行')
  } }
  const dlg = h => h.page.locator('[role=dialog]:visible').last()
  const dsel = async (h, combo, name) => { await dlg(h).locator(`[role=combobox][aria-label="${combo}"]`).click(); await h.page.waitForTimeout(300); await h.option(name) }
  P['C02-05'] = { run: async h => {
    // 小数点对齐段落：对话框只保留不支持编辑的制表位
    let r = await h.find('金额')
    await h.caret(r.from + 1)
    await h.inspector('段落')
    await ins(h).getByRole('button', { name: '制表位…' }).click(); await h.page.waitForTimeout(500)
    const decimal = (await dlg(h).innerText()).replace(/\s+/g, ' ')
    await dlg(h).getByRole('button', { name: '取消' }).click()
    // 表头段落：新增一个带前导符的制表位（对齐方式只有起始、居中、末尾，没有小数点对齐），删除居中制表位
    r = await h.find('Center text')
    await h.caret(r.from - 2)
    await h.inspector('段落')
    await ins(h).getByRole('button', { name: '制表位…' }).click(); await h.page.waitForTimeout(500)
    await dlg(h).getByRole('button', { name: '添加制表位' }).click(); await h.page.waitForTimeout(300)
    await h.fill(dlg(h).locator('input[aria-label="位置 4"]'), 12, 'Tab')
    await dlg(h).locator('[role=combobox][aria-label="对齐方式 4"]').click(); await h.page.waitForTimeout(300)
    const aligns = await h.visible()
    await h.option('末尾对齐')
    await dsel(h, '前导符 4', '点线 ······')
    await dlg(h).getByRole('button', { name: '删除制表位 2' }).click(); await h.page.waitForTimeout(300)
    await dlg(h).getByRole('button', { name: '应用' }).click(); await h.page.waitForTimeout(500)
    return { decimal, aligns, after: await pa(h, 'Center text') }
  } }
  P['C02-06'] = { run: async h => {
    const r = await h.find('红色边框段落')
    await h.caret(r.from + 1)
    await h.inspector('边框与底纹')
    await ins(h).locator('[role=combobox][aria-label="线型"]').click(); await h.page.waitForTimeout(300); await h.option('虚线')
    await h.pickColor(ins(h).locator('button[aria-label="边框颜色"]'), '#46A758')
    await ins(h).locator('button[aria-label="四边框"]').click(); await h.page.waitForTimeout(400)
    await h.pickColor(ins(h).locator('button[aria-label="选择段落底纹颜色"]'), '#F8E9BA')
    return await pa(h, '红色边框段落')
  } }
  P['C02-07'] = { run: async h => {
    let r = await h.find('【与下段同页】')
    await h.caret(r.from + 2)
    await h.inspector('段落')
    const keep = ins(h).getByText('与下段同页', { exact: true })
    await keep.click(); await h.page.waitForTimeout(400)
    const k1 = await pa(h, '【与下段同页】')
    r = await h.find('【段中不分页】')
    await h.caret(r.from + 2)
    await h.inspector('段落')
    await ins(h).getByText('段中不分页', { exact: true }).click(); await h.page.waitForTimeout(400)
    const k2 = await pa(h, '【段中不分页】')
    r = await h.find('紧随标题的正文段落')
    await h.caret(r.from + 2)
    await h.inspector('段落')
    await ins(h).getByText('段前分页', { exact: true }).click(); await h.page.waitForTimeout(600)
    return { k1, k2, k3: await pa(h, '紧随标题的正文段落'), pages: await h.pages() }
  } }
  P['C02-08'] = { run: async h => {
    const a = (await h.find('首字下沉 3 行')).to
    const r = await h.find('排版引擎', 0, a)
    await h.caret(r.from + 3)
    await h.tab('插入'); await h.btn('首字下沉').click(); await h.page.waitForTimeout(500)
    const d = dlg(h)
    await d.getByText('悬挂', { exact: true }).click(); await h.page.waitForTimeout(200)
    const lines = d.locator('input').first()
    const info = await d.evaluate(b => [...b.querySelectorAll('input')].map(i => (i.getAttribute('aria-label') || '') + '=' + i.value))
    await h.fill(d.getByRole('spinbutton').first(), 2, 'Tab')
    await d.getByRole('button', { name: '确定' }).click(); await h.page.waitForTimeout(600)
    return { info, after: await pa(h, '春'), frame: await h.ev(() => { const d = window.classicEditor.editorValue.state.pm.doc; let o = null; d.descendants((n) => { if (o) return false; if (n.isTextblock && n.textContent === '春') { o = JSON.stringify(n.attrs.wordParagraph?.frame ?? n.attrs).slice(0, 300); return false } }); return o }) }
  } }
  P['C02-09'] = { run: async h => {
    const a = (await h.find('中西文之间、中文与数字之间自动加空')).to
    const r = await h.find('使用Word', 0, a)
    await h.caret(r.from + 2)
    await h.inspector('段落')
    await ins(h).getByText('自动调整中文与英文间距', { exact: true }).click(); await h.page.waitForTimeout(300)
    await ins(h).getByText('自动调整中文与数字间距', { exact: true }).click(); await h.page.waitForTimeout(300)
    const r2 = await h.find('他说：')
    await h.caret(r2.from + 2)
    await h.inspector('段落')
    const panel = (await ins(h).innerText()).replace(/\s+/g, ' ')
    return { after: await pa(h, '使用Word', 0, a), hasCompress: /标点挤压|压缩标点/.test(panel) }
  } }
  P['C02-10'] = { run: async h => {
    const r = await h.find('大纲 2 级：适用范围')
    await h.caret(r.from + 2)
    await h.inspector('段落')
    await ins(h).locator('[role=combobox][aria-label="大纲级别"]').click(); await h.page.waitForTimeout(300); await h.option('1 级')
    await h.page.waitForTimeout(600)
    const outline = await h.ev(() => [...document.querySelectorAll('.qk-classic-editor__sidebar')][0]?.innerText.replace(/\s+/g, ' ').slice(0, 300))
    return { after: await pa(h, '大纲 2 级：适用范围'), outline }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C02-01', '可编辑', '开始 → 分散对齐把居中段落改为分散对齐，显示正确')
  G('C02-02', '可编辑', '格式设置 → 段落 → 特殊格式选“悬挂缩进”2 字符，文本之前改为 3 字符，显示随之改变')
  G('C02-03', '可编辑', '格式设置 → 段落 → 行距类型：1.5 倍改为固定值 20 磅，最小值改为多倍 2 倍')
  G('C02-04', '可编辑', '格式设置 → 段落 → 间距：段前单位改为磅并填 12，段后改为 1 行')
  G('C02-05', '部分', '格式设置 → 段落 → 制表位…：能新增带点线前导符的制表位并删除一个，但对齐方式只有起始/居中/末尾，没有小数点对齐；已有小数点制表位的段落对话框不允许编辑')
  G('C02-06', '可编辑', '格式设置 → 边框与底纹：线型改虚线、颜色改绿色后点四边框，底纹改浅黄，显示随之改变')
  G('C02-07', '可编辑', '格式设置 → 段落 → 分页：关闭“与下段同页”、打开“段中不分页”，并给一段勾选“段前分页”，分页随之变化')
  G('C02-08', '可编辑', '插入 → 首字下沉对话框：选“悬挂”，下沉行数改为 2')
  G('C02-09', '部分', '格式设置 → 段落 → 中文排版可关闭中西文、中文数字自动加空；文档级“标点挤压”（只压缩标点符号）在界面里找不到入口')
  G('C02-10', '可编辑', '格式设置 → 段落 → 大纲级别把 2 级改为 1 级，左侧大纲随之更新')
}
// ---- C03 样式 ----
{
  const P = PROBES
  const side = h => h.page.locator('.qk-classic-editor__sidebar--right')
  /** 打开样式管理并进入某个样式的修改表单。 */
  const editStyle = async (h, cardLabel) => {
    await h.inspector('段落')
    await h.page.locator('.qk-inspector__body [role=combobox][aria-label="段落样式"]').click(); await h.page.waitForTimeout(300)
    await h.option('样式管理'); await h.page.waitForTimeout(700)
    await side(h).locator(`button[aria-label="${cardLabel}"]`).click(); await h.page.waitForTimeout(600)
  }
  const typeInto = async (h, loc, text) => { await loc.click(); await h.page.keyboard.press('Meta+a'); await h.page.keyboard.type(text); await h.page.waitForTimeout(200) }
  const styleOf = async (h, text) => { const r = await h.find(text); const m = await h.marks(r.from + 1); return { style: m.attrs.wordStyleId ?? m.attrs.styleId ?? m.attrs.paragraphStyle ?? null, marks: Object.keys(m.marks) } }
  P['C03-01'] = { run: async h => {
    const r = await h.find('继承层级 1')
    await h.caret(r.from + 2)
    await editStyle(h, '继承层级 1 段落样式')
    await side(h).getByText('更多字符属性').click(); await h.page.waitForTimeout(300)
    await typeInto(h, side(h).locator('input[value="楷体"]'), '黑体')
    await side(h).getByRole('button', { name: '保存样式' }).click(); await h.page.waitForTimeout(1000)
    return 'saved'
  } }
  P['C03-02'] = { run: async h => {
    const r = await h.find('无样式段落')
    await h.caret(r.from + 2)
    await editStyle(h, '正文 段落样式')
    const form = (await side(h).innerText()).replace(/\s+/g, ' ')
    const size = side(h).locator('input').nth(2)
    await typeInto(h, size, '12')
    await side(h).getByRole('button', { name: '保存样式' }).click(); await h.page.waitForTimeout(1000)
    return { hasSpacing: /段后|段前|间距/.test(form), form: form.slice(0, 300) }
  } }
  P['C03-03'] = { run: async h => {
    await h.closeInspector()
    await h.selText('普通文字')
    await editStyle(h, '强调字符 字符样式')
    await side(h).getByRole('button', { name: '应用到选区' }).click(); await h.page.waitForTimeout(800)
    const applied = await h.marksOf('普通文字')
    await h.selText('普通文字')
    await editStyle(h, '强调字符 字符样式')
    const color = side(h).locator('input[placeholder="#333333"]')
    await typeInto(h, color, '#00B050'); await h.page.keyboard.press('Tab')
    await side(h).getByRole('button', { name: '保存样式' }).click(); await h.page.waitForTimeout(1000)
    return { applied }
  } }
  P['C03-04'] = { run: async h => {
    await h.closeInspector()
    const r = await h.find('华南')
    await h.context(r.from + 1)
    await h.page.getByRole('menuitem', { name: '选择范围' }).hover(); await h.page.waitForTimeout(300)
    await h.page.getByRole('menuitem', { name: '选择表格' }).click(); await h.page.waitForTimeout(500)
    await h.page.locator('button[aria-label="表格样式"]:visible').click(); await h.page.waitForTimeout(500)
    const pop = h.page.locator('[role=dialog]:visible,[data-part=content]:visible').filter({ hasText: '样式选项' }).last()
    await pop.getByText('镶边行', { exact: true }).click(); await h.page.waitForTimeout(400)
    await pop.getByText('最后一列', { exact: true }).click(); await h.page.waitForTimeout(400)
    const look = await h.ev(() => { let o; window.classicEditor.editorValue.state.pm.doc.descendants(n => { if (o) return false; if (n.type.name === 'wordTable') { o = JSON.stringify(n.attrs).match(/"(tblLook|look)[^}]*}/)?.[0] ?? JSON.stringify(n.attrs).slice(0, 300); return false } }); return o })
    return { look }
  } }
  P['C03-05'] = { run: async h => {
    await h.esc()
    const r = await h.find('标题 1 + 直接格式：红色、小三号')
    await h.select(r.from, r.to)
    const before = await h.marksOf('标题 1 + 直接格式')
    await h.tab('开始'); await h.btn('清除格式').click(); await h.page.waitForTimeout(600)
    const after = await h.marksOf('标题 1 + 直接格式')
    const styleAfterClear = await h.page.locator('[aria-label="段落样式"]:visible').first().innerText()
    // 清除格式会把段落样式一并重置为正文，只能再手动套回标题 1
    await h.page.locator('[aria-label="段落样式"]:visible').first().click(); await h.page.waitForTimeout(300)
    await h.option('标题 1')
    return { before, after, styleAfterClear }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C03-01', '可编辑', '格式设置 → 段落 → 段落样式 → 样式管理 → 修改“继承层级 1”的中文字体为黑体并保存，层级 2、3 随之变化')
  G('C03-02', '部分', '样式管理修改“正文”字号为 12 磅后全文随之变化；但样式表单只有字体、字号、颜色、对齐与行距，没有段前段后，段后间距改不了')
  G('C03-03', '可编辑', '样式管理 → 强调字符 → “应用到选区”给一段文字套用字符样式，再把该样式文字颜色改为绿色并保存，套用处随之变化')
  G('C03-04', '可编辑', '表格浮动工具栏 → 表格样式 → 样式选项：取消“镶边行”、勾选“最后一列”，表格着色随之变化')
  G('C03-05', '部分', '开始 → 清除格式能去掉红色小三号的直接格式，但同时把段落样式重置为“正文”，需再在样式框里重新选“标题 1”才恢复为样式格式')
}
// ---- C04 编号与列表 ----
{
  const P = PROBES
  const dlg = h => h.page.locator('[role=dialog]:visible').last()
  const custom = async h => { await h.tab('开始'); await h.btn('预设编号').click(); await h.page.waitForTimeout(400); await h.page.getByText('自定义…').last().click(); await h.page.waitForTimeout(700); return dlg(h) }
  const dsel = async (h, combo, name) => { await dlg(h).locator(`[role=combobox][aria-label="${combo}"]`).click(); await h.page.waitForTimeout(300); await h.option(name) }
  /** 读取段落前显示的编号文字（布局结果，只读）。 */
  const labels = async (h, from, to) => h.ev(([from, to]) => {
    const d = window.classicEditor.editorValue.state.pm.doc, out = []
    d.nodesBetween(from, to, (n, p) => { if (n.isTextblock) { out.push((n.attrs.wordNumbering ? `[${n.attrs.wordNumbering.numId}/${n.attrs.wordNumbering.level}] ` : '') + n.textContent.slice(0, 12)); return false } })
    return out
  }, [from, to])
  P['C04-01'] = { run: async h => {
    const r = await h.find('适用范围')
    await h.caret(r.to)
    await h.page.keyboard.press('Enter')
    await h.page.keyboard.press('Tab'); await h.page.waitForTimeout(300)
    await h.page.keyboard.insertText('新增条款'); await h.page.waitForTimeout(500)
    return await labels(h, r.from - 10, (await h.find('第三章 检验')).to)
  } }
  P['C04-02'] = { run: async h => {
    const r = await h.find('总则')
    await h.caret(r.from + 1)
    const d = await custom(h)
    const fmt = d.locator('input[type=text]').first()
    const before = await fmt.inputValue()
    await h.fill(fmt, '第%1、', 'Tab')
    await h.fill(d.locator('input[aria-label="起始编号"]'), 3, 'Tab')
    await d.getByRole('button', { name: '应用' }).click(); await h.page.waitForTimeout(800)
    return { before }
  } }
  P['C04-03'] = { run: async h => {
    const r = await h.find('标题之间的正文段落不参与编号。')
    await h.caret(r.from + 2)
    await h.tab('开始')
    await h.page.locator('[aria-label="段落样式"]:visible').first().click(); await h.page.waitForTimeout(300)
    await h.option('标题 2'); await h.page.waitForTimeout(600)
    const p = await h.marks(r.from)
    return { numbering: p.attrs.wordNumbering, style: JSON.stringify(p.attrs.wordParagraph).match(/styleId[^,]*/)?.[0] }
  } }
  P['C04-04'] = { run: async h => {
    const r = await h.find('继续编号：应为 4')
    await h.reveal(r.from)
    const c = await h.coords(r.from)
    await h.page.mouse.click(c.left - 20, (c.top + c.bottom) / 2); await h.page.waitForTimeout(500)
    const menu = await h.visible()
    await h.option('重新编号'); await h.page.waitForTimeout(600)
    return { menu, after: (await h.marks(r.from)).attrs.wordNumbering }
  } }
  P['C04-05'] = { run: async h => {
    const r = await h.find('第二级：应显示 1.1')
    await h.caret(r.from + 1)
    const d = await custom(h)
    await d.locator('input[value=multilevel]').click({ force: true }); await h.page.waitForTimeout(400)
    const texts = []
    for (const t of ['样式', '缩进', '字体']) { await d.getByRole('tab', { name: t }).click(); await h.page.waitForTimeout(300); texts.push((await d.innerText()).replace(/\s+/g, ' ')) }
    await d.getByRole('button', { name: '取消' }).click()
    return { legal: texts.some(t => /正规/.test(t)) }
  } }
  P['C04-06'] = { run: async h => {
    const r = await h.find('Symbol 字体圆点')
    await h.caret(r.from + 2)
    await h.tab('开始'); await h.btn('预设项目符号').click(); await h.page.waitForTimeout(400)
    await h.page.locator('[role=menuitem]:visible,[role=option]:visible,button:visible').filter({ hasText: '菱形' }).last().click(); await h.page.waitForTimeout(600)
    return (await h.marks(r.from)).attrs.wordNumbering
  } }
  P['C04-07'] = { run: async h => {
    let r = await h.find('列表项正文较长', 0, (await h.find('编号后为制表符（默认')).to)
    await h.caret(r.from + 2)
    let d = await custom(h)
    await d.getByRole('tab', { name: '缩进' }).click(); await h.page.waitForTimeout(300)
    await dsel(h, '编号之后', '空格')
    await d.getByRole('button', { name: '应用' }).click(); await h.page.waitForTimeout(700)
    // 单独设置的制表位：经段落“制表位…”对话框改位置
    r = await h.find('列表项正文较长', 0, (await h.find('单独设置制表位 42 磅')).to)
    await h.caret(r.from + 2)
    await h.inspector('段落')
    await h.page.locator('.qk-inspector__body').getByRole('button', { name: '制表位…' }).click(); await h.page.waitForTimeout(500)
    const tabsDlg = (await dlg(h).innerText()).replace(/\s+/g, ' ')
    const pos = dlg(h).locator('input[aria-label="位置 1"]')
    let moved = false
    if (await pos.count()) { await dsel(h, '位置 1 单位', '磅'); await h.fill(pos, 60, 'Tab'); moved = true; await dlg(h).getByRole('button', { name: '应用' }).click() }
    else await dlg(h).getByRole('button', { name: '取消' }).click()
    await h.page.waitForTimeout(600)
    return { tabsDlg: tabsDlg.slice(0, 200), moved, tabs: (await h.marks(r.from)).attrs.wordParagraph?.tabs }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C04-01', '可编辑', '在“适用范围”后回车、按 Tab 降级并输入，新项显示 1.1.1，后续“术语”“缩略语”顺延为 1.1.2、1.1.3')
  G('C04-02', '可编辑', '开始 → 编号下拉 → 自定义…：编号样式改为“第%1、”、起始编号改为 3，显示“第三、”“第四、”')
  G('C04-03', '可编辑', '段落样式框把正文段落改为“标题 2”，自动获得 1.3 编号，后续标题不受影响')
  G('C04-04', '可编辑', '单击编号弹出“重新编号 / 继续编号”，选“重新编号”后该项从 1 开始')
  G('C04-05', '仅保留', '正规形式编号显示正确，但自定义编号对话框（样式、缩进、字体三页）与右键菜单都没有“正规形式编号”开关')
  G('C04-06', '可编辑', '开始 → 项目符号下拉选“菱形”，第一级符号改为 ◆')
  G('C04-07', '部分', '自定义编号 → 缩进 → 编号之后可把制表符改为空格；但对话框没有编号制表位位置，段落“制表位…”里也看不到该制表位，制表位位置改不了')
}
// ---- C05 页面与分节 ----
{
  const P = PROBES
  const pop = h => h.page.locator('[role=dialog]:visible,[data-part=content]:visible').filter({ has: h.page.locator('input,button') }).last()
  const pbtn = async (h, b) => { await h.tab('页面'); await h.btn(b).click(); await h.page.waitForTimeout(500); return pop(h) }
  /** 光标所在节的属性摘要（只读）。 */
  const sect = async (h, text) => { const r = await h.find(text); return h.ev(pos => { const $p = window.classicEditor.editorValue.state.pm.doc.resolve(pos); for (let d = $p.depth; d > 0; d--) { const n = $p.node(d); if (n.type.name === 'wordSection') return JSON.stringify(n.attrs).replace(/"litAst[^]*?(,"|$)/, '').slice(0, 700) } return null }, r.from) }
  const sectKey = async (h, text, keys) => { const s = await sect(h, text); const o = {}; for (const k of keys) { const m = s && s.match(new RegExp('"' + k + '":(\\{[^}]*\\}|"[^"]*"|[^,}]*)')); o[k] = m?.[1] } return o }
  P['C05-01'] = { run: async h => {
    let r = await h.find('第 2 页：A4 横向')
    await h.caret(r.from + 3)
    let p = await pbtn(h, '纸张方向')
    await h.page.getByRole('button', { name: '纵向' }).or(h.page.getByRole('menuitem', { name: '纵向' })).or(h.page.getByRole('option', { name: '纵向' })).last().click(); await h.page.waitForTimeout(800)
    r = await h.find('第 3 页：B5')
    await h.caret(r.from + 3)
    p = await pbtn(h, '纸张大小')
    await p.getByText('A4', { exact: true }).first().click(); await h.page.waitForTimeout(800)
    return { s2: await sect(h, '第 2 页：A4 横向'), s3: await sect(h, '第 3 页：B5') }
  } }
  P['C05-02'] = { run: async h => {
    const r = await h.find('上边距 3.7 cm')
    await h.caret(r.from + 3)
    const p = await pbtn(h, '页边距')
    const fields = await p.innerText()
    await h.fill(p.locator('input[aria-label="上"]'), 3, 'Tab')
    await h.fill(p.locator('input[aria-label="左"]'), 3, 'Tab')
    await p.getByRole('button', { name: '应用' }).click(); await h.page.waitForTimeout(800)
    return { gutter: /装订/.test(fields), s: await sect(h, '上边距 3.7 cm') }
  } }
  P['C05-03'] = { run: async h => {
    const r = await h.find('第 1 节：由“下一页”分节符开始。')
    await h.caret(r.to)
    await h.tab('插入'); await h.btn('分节符').click(); await h.page.waitForTimeout(400)
    await h.option('奇数页'); await h.page.waitForTimeout(800)
    const ctx = await h.context(r.from + 2); await h.esc()
    return { ctx, pages: await h.pages() }
  } }
  P['C05-04'] = { run: async h => {
    const r = await h.find('【两栏】')
    await h.caret(r.from + 3)
    let p = await pbtn(h, '分栏')
    await h.option('三栏').catch(async () => { await p.getByText('三栏', { exact: true }).click() }); await h.page.waitForTimeout(700)
    p = await pbtn(h, '分栏')
    await p.locator('input[type=checkbox]').first().click({ force: true }); await h.page.waitForTimeout(700)
    await h.esc()
    const r2 = await h.find('第二栏宽 4.59 cm：')
    await h.caret(r2.to)
    await h.tab('插入'); await h.btn('分栏符').click(); await h.page.waitForTimeout(700)
    return { s: await sectKey(h, '【两栏】', ['columns', 'count', 'separator', 'space']) , raw: (await sect(h, '【两栏】')).match(/col[^\]]*/i)?.[0]?.slice(0, 200) }
  } }
  P['C05-05'] = { run: async h => {
    const r = await h.find('公文版心：')
    await h.caret(r.from + 2)
    const p = await pbtn(h, '文档网格')
    const before = (await p.innerText()).replace(/\s+/g, ' ')
    const lines = p.locator('input[aria-label="每页行数"]')
    const chars = p.locator('input[aria-label="每行字数"]')
    if (await chars.count()) await h.fill(chars, 30, 'Tab')
    await h.fill(lines, 24, 'Tab')
    await p.getByRole('button', { name: '应用' }).click(); await h.page.waitForTimeout(800)
    return { before: before.slice(0, 200), s: (await sect(h, '公文版心：')).match(/"(documentGrid|docGrid)[^}]*}/)?.[0] }
  } }
  P['C05-06'] = { run: async h => {
    const r = await h.find('页面四周有边框')
    await h.caret(r.from + 2)
    const p = await pbtn(h, '页面边框')
    await p.getByText('虚线', { exact: true }).click(); await h.page.waitForTimeout(300)
    await p.locator('[role=combobox][aria-label="应用于"]').click(); await h.page.waitForTimeout(300); await h.option('仅首页')
    await p.getByRole('button', { name: '应用' }).click(); await h.page.waitForTimeout(800)
    return (await sect(h, '页面四周有边框')).match(/"pageBorders[^]*?\}\}/)?.[0]?.slice(0, 400)
  } }
  P['C05-07'] = { run: async h => {
    const r = await h.find('本节开启行号')
    await h.caret(r.from + 2)
    let p = await pbtn(h, '行号')
    await p.locator('input[value=none]').click({ force: true }); await h.page.waitForTimeout(600)
    const off = (await sect(h, '本节开启行号')).match(/"lineNumbering[^}]*}?/)?.[0]
    await h.esc()
    p = await pbtn(h, '行号')
    await p.locator('input[value=newPage]').click({ force: true }); await h.page.waitForTimeout(400)
    await h.fill(p.locator('input[aria-label="起始编号"]'), 5, 'Tab')
    await h.fill(p.locator('input[aria-label="行号间隔"]'), 2, 'Tab')
    await h.page.waitForTimeout(600)
    await h.esc()
    return { off, on: (await sect(h, '本节开启行号')).match(/"lineNumbering[^}]*}?/)?.[0] }
  } }
  P['C05-08'] = { run: async h => {
    const r = await h.find('本探针跨 2 页：本页内容在版心内垂直居中')
    await h.caret(r.from + 2)
    const p = await pbtn(h, '垂直对齐')
    await h.option('顶端对齐').catch(async () => { await p.getByText('顶端对齐', { exact: true }).click() }); await h.page.waitForTimeout(700)
    return (await sect(h, '本探针跨 2 页：本页内容在版心内垂直居中')).match(/"vertical[^,]*/i)?.[0]
  } }
  P['C05-09'] = { run: async h => {
    let r = await h.find('本探针跨 2 页：本页页眉中有倾斜')
    await h.caret(r.from + 2)
    let p = await pbtn(h, '水印')
    await p.getByRole('button', { name: '严禁复制', exact: true }).click(); await h.page.waitForTimeout(300)
    await p.locator('input[value=section]').click({ force: true }); await h.page.waitForTimeout(300)
    const sectionDisabled = await p.getByRole('button', { name: '应用' }).isDisabled()
    await p.locator('input[value=document]').click({ force: true }); await h.page.waitForTimeout(300)
    await p.getByRole('button', { name: '应用' }).click(); await h.page.waitForTimeout(1200)
    await h.esc()
    r = await h.find('图片水印页。')
    await h.caret(r.from + 2)
    p = await pbtn(h, '水印')
    await p.locator('input[value=section]').click({ force: true }); await h.page.waitForTimeout(300)
    const deleteDisabled = await p.getByRole('button', { name: '删除水印' }).isDisabled()
    await h.esc()
    await h.reveal(r.from, 500)
    return { sectionDisabled, deleteDisabled }
  } }
  P['C05-10'] = { run: async h => {
    const r = await h.find('页面颜色为浅黄色')
    await h.caret(r.from + 2)
    const p = await pbtn(h, '背景')
    await h.page.locator('[role=option][aria-label="#E2F0D9"]:visible').first().click(); await h.page.waitForTimeout(500)
    const apply = p.getByRole('button', { name: '应用' })
    if (await apply.isVisible().catch(() => false) && !(await apply.isDisabled())) await apply.click()
    await h.page.waitForTimeout(600); await h.esc()
    return 'ok'
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C05-01', '可编辑', '页面 → 纸张方向把横向节改为纵向，页面 → 纸张大小把 B5 节改为 A4（应用到当前节）')
  G('C05-02', '部分', '页面 → 页边距 → 自定义页边距可改上下左右并应用到当前节，但没有装订线及其位置的设置项')
  G('C05-03', '部分', '插入 → 分节符能新插入奇数页分节符；已有分节符的类型（下一页改连续）在分节符菜单、右键菜单和页面设置里都没有修改入口')
  G('C05-04', '可编辑', '页面 → 分栏：两栏改为三栏，取消分隔线；插入 → 分栏符在栏中插入分栏符')
  G('C05-05', '可编辑', '页面 → 文档网格：每行字数改为 30、每页行数改为 24 后应用')
  G('C05-06', '可编辑', '页面 → 页面边框：线型改为虚线，应用于改为“仅首页”')
  G('C05-07', '可编辑', '页面 → 行号：先选“无”关闭行号，再选“每页重编”打开，起始编号改为 5、行号间隔改为 2')
  G('C05-08', '可编辑', '页面 → 垂直对齐把居中节改为顶端对齐（节属性已改；导入时版心居中在画面上未体现）')
  G('C05-09', '部分', '页面 → 水印能把文字改为“严禁复制”，但改文字时“应用于当前节”不可用，只能应用到整篇，图片水印页也被换成文字水印；删除水印可按当前节，两项无法各自只作用于本节')
  G('C05-10', '可编辑', '页面 → 背景选浅绿色，所有页面背景随之改变')
}
// ---- C06 页眉页脚与页码 ----
{
  const P = PROBES
  /** 文档位置所在页序号（按页面占位元素的矩形判断）。 */
  const pageOf = async (h, pos) => { await h.reveal(pos); const c = await h.coords(pos); return h.ev(c => { const ps = [...document.querySelectorAll('[data-qk-page-placeholder]')]; const p = ps.find(e => { const r = e.getBoundingClientRect(); return c.top >= r.top && c.top <= r.bottom }); return p ? Number(p.dataset.qkPagePlaceholder) : -1 }, c) }
  /** 双击页面顶部或底部进入页眉/页脚编辑，光标移到行尾。 */
  const enterHF = async (h, page, footer = false) => {
    const el = h.page.locator(`[data-qk-page-placeholder="${page}"]`)
    for (let k = 0; k < 4; k++) {
      await el.evaluate(e => e.scrollIntoView({ block: 'center' })); await h.page.waitForTimeout(800)
      const box = await el.boundingBox()
      await h.page.mouse.dblclick(box.x + box.width / 2, footer ? box.y + box.height - 72 : box.y + 66); await h.page.waitForTimeout(800)
      if (await h.page.locator('button[aria-label="页眉页脚选项"]:visible').count()) break
    }
    await h.page.keyboard.press('End'); await h.page.waitForTimeout(200)
    return h.sel()
  }
  const exitHF = async h => { const b = h.page.locator('button[aria-label="关闭页眉"]:visible,button[aria-label="关闭页脚"]:visible').first(); if (await b.count()) await b.click(); else await h.esc(); await h.page.waitForTimeout(500) }
  const hfOptions = async h => { await h.page.locator('button[aria-label="页眉页脚选项"]:visible').click(); await h.page.waitForTimeout(400); return h.page.locator('[data-part=content]:visible,[role=menu]:visible,[role=dialog]:visible').filter({ hasText: '首页不同' }).last() }
  const storyText = async h => h.ev(() => { const o = []; window.classicEditor.editorValue.state.pm.doc.descendants((n, p) => { if (n.type.name === 'wordStory') { o.push(n.textContent.slice(0, 40)); return false } }); return o })
  const sectAttrs = async (h, text) => { const r = await h.find(text); return h.ev(pos => { const $p = window.classicEditor.editorValue.state.pm.doc.resolve(pos); for (let d = $p.depth; d > 0; d--) { const n = $p.node(d); if (n.type.name === 'wordSection') return JSON.stringify({ t: n.attrs.titlePage, h: n.attrs.headers, f: n.attrs.footers, pn: n.attrs.pageNumber, m: n.attrs.margins && { header: n.attrs.margins.header, footer: n.attrs.margins.footer } }) } }, r.from) }
  P['C06-01'] = { run: async h => {
    const pg = await pageOf(h, (await h.find('C06-01 ')).from)
    const s = await enterHF(h, pg)
    await h.page.keyboard.insertText('（已修改）'); await h.page.waitForTimeout(400)
    const o = await hfOptions(h)
    await o.getByText('首页不同', { exact: true }).click(); await h.page.waitForTimeout(600)
    await h.esc(); await exitHF(h)
    return { s, stories: (await storyText(h)).filter(t => t.includes('C06-01')), sect: await sectAttrs(h, '本探针跨 2 页。本节勾选') }
  } }
  P['C06-02'] = { run: async h => {
    const pg = await pageOf(h, (await h.find('C06-02 ')).from)
    await enterHF(h, pg, true)
    await h.page.keyboard.insertText('（奇数页已改）'); await exitHF(h)
    await enterHF(h, pg + 1, true)
    await h.page.keyboard.insertText('（偶数页已改）'); await exitHF(h)
    const el = h.page.locator(`[data-qk-page-placeholder="${pg}"]`); await el.evaluate(e => e.scrollIntoView({ block: 'start' }))
    return (await storyText(h)).filter(t => t.includes('页脚'))
  } }
  P['C06-03'] = { run: async h => {
    const pg = await pageOf(h, (await h.find('第二节：页眉沿用第一节')).from)
    await enterHF(h, pg)
    const optBtn = h.page.locator('button[aria-label="页眉页脚选项"]:visible')
    let o = await hfOptions(h)
    const opts = (await o.innerText()).replace(/\s+/g, ' ')
    await o.getByText('链接到前一节', { exact: true }).click(); await h.page.waitForTimeout(600)
    if (await o.isVisible()) await optBtn.click()
    await h.page.waitForTimeout(300)
    const s1 = await h.sel()
    await h.page.keyboard.press('End')
    await h.page.keyboard.insertText('（第二节独立页眉）'); await h.page.waitForTimeout(500)
    const unlinked = await sectAttrs(h, '第二节：页眉沿用第一节')
    await h.page.screenshot({ path: '.work/edit/classic/hf.png' })
    o = await hfOptions(h)
    await o.getByText('链接到前一节', { exact: true }).click(); await h.page.waitForTimeout(600)
    const dialog = await h.visible()
    if (await o.isVisible()) await optBtn.click()
    await exitHF(h)
    return { opts, s1, unlinked, relinked: await sectAttrs(h, '第二节：页眉沿用第一节'), dialog }
  } }
  const pnPop = async h => { await h.tab('页面'); await h.btn('页码').click(); await h.page.waitForTimeout(500); return h.page.locator('[data-part=content]:visible,[role=dialog]:visible').filter({ hasText: '编号格式' }).last() }
  P['C06-04'] = { run: async h => {
    const r = await h.find('本探针跨 4 页。第一节为前言')
    await h.caret(r.from + 2)
    let p = await pnPop(h)
    await p.locator('[role=combobox][aria-label="编号格式"]').click(); await h.page.waitForTimeout(300)
    await h.option(/^1, 2, 3/); await h.page.waitForTimeout(500)
    p = await pnPop(h)
    await h.fill(p.locator('input[aria-label="起始页码"]'), 3); await h.page.waitForTimeout(500)
    await h.esc()
    return await sectAttrs(h, '本探针跨 4 页。第一节为前言')
  } }
  P['C06-05'] = { run: async h => {
    // 页码面板的位置项全部禁用；页脚编辑状态下点功能区任何按钮都会退出页脚，域无法插到页脚
    const pg = await pageOf(h, (await h.find('第 2 页：页脚应为', 0, (await h.find('C06-05 ')).from)).from)
    await h.tab('插入')
    const s0 = await enterHF(h, pg, true)
    await h.btn('引用').click(); await h.page.waitForTimeout(400)
    const s1 = await h.sel()
    await h.esc()
    await h.tab('页面'); await h.btn('页码').click(); await h.page.waitForTimeout(500)
    const positions = await h.ev(() => [...document.querySelectorAll('[role=option][aria-describedby]')].filter(e => e.getClientRects().length).map(e => e.getAttribute('aria-disabled')))
    await h.page.locator('[role=option][aria-label="第 x 页共 y 页"]:visible').click(); await h.page.waitForTimeout(600)
    await h.esc()
    return { inFooter: s0, afterRibbonClick: s1, positions, stories: (await storyText(h)).filter(t => /第.*页/.test(t)) }
  } }
  P['C06-06'] = { run: async h => {
    const pg = await pageOf(h, (await h.find('C06-06 ')).from)
    await enterHF(h, pg)
    const el = h.page.locator(`[data-qk-page-placeholder="${pg}"]`)
    let box = await el.boundingBox()
    // 鼠标点页眉表格单元格不会移动光标，只能从页眉段落末尾按下方向键进入右上格
    await h.page.mouse.click(box.x + 650, box.y + 107); await h.page.waitForTimeout(500)
    const clickSel = await h.sel()
    await h.page.keyboard.press('ArrowDown'); await h.page.keyboard.press('End')
    await h.page.keyboard.insertText('-B'); await h.page.waitForTimeout(500)
    // 拖动右上角浮动图片 B
    box = await el.boundingBox()
    const x = box.x + 712, y = box.y + 53
    await h.page.mouse.click(x, y); await h.page.waitForTimeout(400)
    const pic = await h.sel()
    const attrs = () => h.ev(p => (JSON.stringify(window.classicEditor.editorValue.state.pm.doc.nodeAt(p)?.attrs) || "").slice(0, 400), pic[0])
    const a0 = await attrs()
    await h.page.mouse.move(x, y); await h.page.mouse.down()
    for (let i = 1; i <= 10; i++) { await h.page.mouse.move(x - 12 * i, y + 3 * i); await h.page.waitForTimeout(30) }
    await h.page.mouse.up(); await h.page.waitForTimeout(600)
    return { clickSel, pic, a0, a1: await attrs(), cells: await h.ev(() => { const o = []; window.classicEditor.editorValue.state.pm.doc.descendants(n => { if (n.isTextblock && /QK-PROBE/.test(n.textContent)) o.push(n.textContent) }); return o }) }
  } }
  P['C06-07'] = { run: async h => {
    const pg = await pageOf(h, (await h.find('C06-07 ')).from)
    const el = h.page.locator(`[data-qk-page-placeholder="${pg}"]`)
    await el.evaluate(e => e.scrollIntoView({ block: 'center' })); await h.page.waitForTimeout(800)
    const box = await el.boundingBox()
    await h.page.mouse.dblclick(box.x + box.width / 2, box.y + 40); await h.page.waitForTimeout(800)
    const s0 = await h.sel()
    // 页眉工具条“距顶端”改为 2 厘米
    const i = h.page.locator('input[aria-label="距顶端"]:visible')
    await i.click(); await h.page.keyboard.press('Meta+A'); await h.page.keyboard.insertText('2'); await h.page.keyboard.press('Enter'); await h.page.waitForTimeout(800)
    const sect = await sectAttrs(h, '本节页眉与页脚距页面边界均为 1 cm')
    // 打开“边框与底纹”会退出页眉编辑，选区落回正文，无法改页眉段落边框
    await h.inspector('边框与底纹'); await h.page.waitForTimeout(400)
    const s1 = await h.sel()
    await h.closeInspector()
    return { s0, s1, sect }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C06-01', '可编辑', '双击页眉进入编辑修改首页页眉文字，再在“页眉页脚选项”中取消“首页不同”，结果正确。')
  G('C06-02', '可编辑', '双击页脚分别修改奇数页与偶数页页脚文字，两套页脚各自生效。')
  G('C06-03', '可编辑', '在第二节页眉经“页眉页脚选项”取消“链接到前一节”后输入新文字，再重新链接，结果正确。')
  G('C06-04', '仅保留', '页码显示正确，但“页面 → 页码”中修改编号格式与起始页码不生效，位置选项均不可用。')
  G('C06-05', '仅保留', '“第 x 页共 y 页”页脚显示正确，但页脚编辑时点击功能区会退出页脚，页码位置不可用，无法在页脚插入页码或总页数域。')
  G('C06-06', '部分', '页眉表格单元格可输入、浮动图片可拖动，但鼠标点不进页眉表格单元格，只能从页眉段落按方向键进入。')
  G('C06-07', '部分', '页眉工具条“距顶端”可改距离，但打开“边框与底纹”或右键都会退出页眉编辑，无法修改页眉边框线。')
}
// ---- C07 表格 ----
{
  const P = PROBES
  const TB = '[role=toolbar]:has(button[aria-label="表格设置"])'
  /** 在文档位置右键，点开菜单项（可带子菜单项）。 */
  const ctxItem = async (h, pos, item, sub) => {
    await h.esc(); await h.reveal(pos, 650)
    const c = await h.coords(pos)
    await h.page.mouse.click(c.left + 1, (c.top + c.bottom) / 2, { button: 'right' }); await h.page.waitForTimeout(500)
    const m = h.page.getByRole('menuitem', { name: item, exact: true }).first()
    if (sub) { await m.hover(); await h.page.waitForTimeout(400); await h.page.getByRole('menuitem', { name: sub, exact: true }).first().click() }
    else await m.click()
    await h.page.waitForTimeout(600)
  }
  /** 表格浮动工具条按钮。 */
  const tb = h => label => h.page.locator(`${TB} button[aria-label="${label}"]:visible`).first()
  /** 位置所在最内层表格的结构摘要（只读）。 */
  const tableAt = (h, pos) => h.ev(pos => {
    const st = window.classicEditor.editorValue.state.pm, $p = st.doc.resolve(pos)
    let t = null, tp = 0
    for (let d = $p.depth; d > 0; d--) if ($p.node(d).type.name === 'wordTable') { t = $p.node(d); tp = $p.before(d); break }
    if (!t) return null
    const rows = []
    t.forEach(r => { const cells = []; r.forEach(c => cells.push(c.textContent.slice(0, 12) + (c.attrs.colspan > 1 ? `[c${c.attrs.colspan}]` : '') + (c.attrs.rowspan > 1 ? `[r${c.attrs.rowspan}]` : ''))); rows.push(cells.join(' | ')) })
    return { pos: tp, rows }
  }, pos)
  /** 位置所在行与单元格、表格的属性 JSON（只读）。 */
  const attrsAt = (h, pos) => h.ev(pos => {
    const $p = window.classicEditor.editorValue.state.pm.doc.resolve(pos), o = {}
    for (let d = $p.depth; d > 0; d--) { const n = $p.node(d); if (/wordTable(Row|Cell)?$/.test(n.type.name) && !o[n.type.name]) o[n.type.name] = JSON.stringify(n.attrs).slice(0, 700) }
    return o
  }, pos)
  /** 从一个单元格文字拖到另一个单元格（越过文字末尾 20px），形成单元格选区。 */
  const dragCells = async (h, from, to) => {
    await h.reveal(from)
    const A = await h.coords(from), B = await h.coords(to)
    const ya = (A.top + A.bottom) / 2, yb = (B.top + B.bottom) / 2
    await h.page.mouse.click(A.left + 2, ya); await h.page.waitForTimeout(500)
    await h.page.mouse.down()
    for (let i = 1; i <= 15; i++) { await h.page.mouse.move(A.left + 2 + (B.left + 20 - A.left) * i / 15, ya + (yb - ya) * i / 15); await h.page.waitForTimeout(30) }
    await h.page.mouse.up(); await h.page.waitForTimeout(600)
  }
  const after = async (h, id) => (await h.find(id + ' ')).from
  P['C07-01'] = { run: async h => {
    const a = await after(h, 'C07-01')
    const m = await h.find('横向合并 2 列', 0, a)
    await ctxItem(h, m.from + 2, '取消合并单元格')
    const t1 = await tableAt(h, m.from + 2)
    const b5 = await h.find('B5', 0, a), c5 = await h.find('C5', 0, a)
    await dragCells(h, b5.from, c5.to)
    const s = await h.sel()
    await tb(h)('合并单元格').click(); await h.page.waitForTimeout(600)
    return { t1: t1.rows, s, t2: (await tableAt(h, (await h.find('B5', 0, a)).from)).rows }
  } }
  /** 打开“更多表格操作”，点选“所选行的分页”下的复选项。 */
  const rowOption = async (h, name) => {
    await tb(h)('更多表格操作').click(); await h.page.waitForTimeout(500)
    await h.page.getByRole('menuitemcheckbox', { name, exact: true }).or(h.page.getByRole('menuitem', { name, exact: true })).first().click()
    await h.page.waitForTimeout(600)
  }
  /** 右键 → 选择范围 → 选择行。 */
  const selectRow = async (h, pos) => ctxItem(h, pos, '选择范围', '选择行')
  P['C07-02'] = { run: async h => {
    const a = await after(h, 'C07-02')
    const no = await h.find('No.', 0, a)
    if (!(await h.find('新行', 0, a))) { await ctxItem(h, no.from + 1, '插入行或列', '在下方插入行'); await h.page.keyboard.insertText('新行'); await h.page.waitForTimeout(400) }
    const t1 = (await tableAt(h, no.from + 1)).rows.slice(0, 4)
    const r1 = await h.find('序号', 0, a)
    const hdr = async () => JSON.parse((await attrsAt(h, r1.from + 1)).wordTableRow.replace(/,"condi.*$/, '}').replace(/^.*"isHeader"/, '{"isHeader"')).isHeader
    const v0 = await hdr()
    const flip = async () => { await selectRow(h, r1.from + 1); await rowOption(h, '重复标题行'); return hdr() }
    const v1 = await flip(), v2 = await flip(), v3 = await flip()
    return { t1, v0, v1, v2, v3, pages: await h.pages() }
  } }
  /** 行属性中的某个字段（只读）。 */
  const rowField = async (h, pos, key) => h.ev(([pos, key]) => { const $p = window.classicEditor.editorValue.state.pm.doc.resolve(pos); for (let d = $p.depth; d > 0; d--) if ($p.node(d).type.name === 'wordTableRow') return $p.node(d).attrs[key] }, [pos, key])
  P['C07-03'] = { run: async h => {
    const a = await after(h, 'C07-03')
    const r = await h.find('第 2 行：禁止跨页断开', 0, a)
    const v0 = await rowField(h, r.from + 1, 'cantSplit')
    const p0 = await h.pages()
    const flip = async () => { await selectRow(h, r.from + 1); await rowOption(h, '允许跨页断行'); return rowField(h, r.from + 1, 'cantSplit') }
    const v1 = await flip(); const p1 = await h.pages()
    const v2 = await flip(); const p2 = await h.pages()
    return { v0, v1, p0, p1, v2, p2 }
  } }
  P['C07-04'] = { run: async h => {
    const a = await after(h, 'C07-04')
    const r = await h.find('内 5', 0, a)
    await h.esc(); await h.caret(r.to)
    await h.page.keyboard.insertText('（改）'); await h.page.waitForTimeout(400)
    await ctxItem(h, r.from + 1, '插入行或列', '在下方插入行')
    await h.page.keyboard.insertText('新嵌套行'); await h.page.waitForTimeout(400)
    return { inner: (await tableAt(h, r.from + 1)).rows, outer: await h.ev(p => window.classicEditor.editorValue.state.pm.doc.textBetween(p, p + 200, '|').slice(0, 160), a) }
  } }
  /** 单元格属性中的边框 JSON（只读）。 */
  const cellBorders = async (h, pos) => h.ev(pos => { const $p = window.classicEditor.editorValue.state.pm.doc.resolve(pos); for (let d = $p.depth; d > 0; d--) if ($p.node(d).type.name === 'wordTableCell') return JSON.stringify($p.node(d).attrs.borders) }, pos)
  /** 打开“选择边框位置”面板。 */
  const borderPanel = async h => { await tb(h)('选择边框位置').click(); await h.page.waitForTimeout(500); return h.page.locator('[data-part=content]:visible').filter({ has: h.page.locator('button[aria-label="清除斜线"]') }).last() }
  P['C07-05'] = { run: async h => {
    const a = (await h.find('最后一行首格有', 0, await after(h, 'C07-05'))).to
    const r = await h.find('季度', 0, a)
    // 点在右对齐文字的末尾会落到单元格边线上变成单元格选区，所以点在文字中间再按 End
    await h.esc(); await h.caret(r.from + 1); await h.page.keyboard.press('End')
    await h.page.keyboard.insertText('（年）'); await h.page.waitForTimeout(400)
    const b0 = await cellBorders(h, r.from + 1)
    await ctxItem(h, r.from + 1, '选择范围', '选择单元格')
    const p = await borderPanel(h)
    await p.locator('button[aria-label="清除斜线"]').click(); await h.page.waitForTimeout(600)
    await h.esc()
    return { b0, b1: await cellBorders(h, r.from + 1), text: await h.ev(p => window.classicEditor.editorValue.state.pm.doc.textBetween(p, p + 20, '|'), r.from) }
  } }
  /** 单元格属性 JSON（只读）。 */
  const cellAttrs = async (h, pos) => h.ev(pos => { const $p = window.classicEditor.editorValue.state.pm.doc.resolve(pos); for (let d = $p.depth; d > 0; d--) if ($p.node(d).type.name === 'wordTableCell') { const a = $p.node(d).attrs; return JSON.stringify({ m: a.cellMargins, v: a.verticalAlignment ?? a.verticalAlign, t: a.textDirection, w: a.width ?? a.colwidth, s: a.backgroundColor, b: a.borders }) } }, pos)
  /** 打开“表格设置”并切到某个分页，返回弹层。 */
  const params = async (h, tab) => {
    await tb(h)('表格设置').click(); await h.page.waitForTimeout(600)
    const d = h.page.locator('.qk-table-toolbar-parameters:visible').last()
    if (tab) { await d.getByRole('tab', { name: tab, exact: true }).click(); await h.page.waitForTimeout(400) }
    return d
  }
  /** 弹层里的下拉选择（触发按钮按 aria-label）。 */
  const pick = async (h, scope, label, option) => { await scope.locator(`button[aria-label="${label}"]`).first().click(); await h.page.waitForTimeout(400); await h.option(option) }
  P['C07-06'] = { run: async h => {
    const a = await after(h, 'C07-06')
    const c1 = await h.find('默认', 0, a)
    await ctxItem(h, c1.from + 1, '选择范围', '选择单元格')
    const d = await params(h, '单元格')
    await pick(h, d, '左边距', '指定值')
    await h.fill(d.locator('input[aria-label="左边距"]'), 1, 'Tab')
    await d.getByRole('button', { name: '应用单元格边距' }).click(); await h.page.waitForTimeout(600)
    await h.esc()
    const m = await cellAttrs(h, c1.from + 1)
    const c2 = await h.find('顶端对齐', 0, a)
    await ctxItem(h, c2.from + 1, '选择范围', '选择单元格')
    await tb(h)('单元格垂直对齐').click(); await h.page.waitForTimeout(400); await h.option('底端对齐')
    await h.esc()
    await ctxItem(h, c2.from + 1, '选择范围', '选择单元格')
    await tb(h)('单元格垂直对齐').click(); await h.page.waitForTimeout(400); await h.option('竖排')
    await h.esc()
    return { m, v: await cellAttrs(h, c2.from + 1) }
  } }
  P['C07-07'] = { run: async h => {
    const a = await after(h, 'C07-07')
    const c1 = await h.find('列宽固定为 5.29 cm', 0, a)
    const grid = () => h.ev(p => { const $p = window.classicEditor.editorValue.state.pm.doc.resolve(p); for (let d = $p.depth; d > 0; d--) if ($p.node(d).type.name === 'wordTable') { const t = $p.node(d); return JSON.stringify(t.attrs.grid.map(g => g.width.value)) + ' ' + t.attrs.tableLayout } }, c1.from + 1)
    const g0 = await grid()
    await h.esc(); await h.caret(c1.from + 2)
    // 列边界在列标尺左端 + 前两列宽（dxa / 15 = CSS 像素）
    const rail = await h.page.locator('.qk-editor-table__column-rail:visible').first().boundingBox()
    const c = await h.coords(c1.from)
    await h.page.mouse.move(rail.x + (1200 + 3000) / 15, c.top + 28); await h.page.waitForTimeout(500)
    const hd = h.page.locator('.qk-editor-table__resize-handle[aria-label*="列宽"]:visible').first()
    const label = await hd.getAttribute('aria-label')
    const b = await hd.boundingBox()
    const x = b.x + b.width / 2, y = b.y + b.height / 2
    await h.page.mouse.move(x, y); await h.page.waitForTimeout(200)
    await h.page.mouse.down(); for (let i = 1; i <= 10; i++) { await h.page.mouse.move(x - 6 * i, y); await h.page.waitForTimeout(40) } await h.page.mouse.up(); await h.page.waitForTimeout(600)
    // 查找“根据内容调整”入口：表格设置各分页与更多表格操作中均没有
    await ctxItem(h, c1.from + 1, '选择范围', '选择表格')
    const d = await params(h, '表格')
    const texts = await d.innerText()
    await h.esc()
    return { g0, label, g1: await grid(), autofit: /根据内容|自动调整/.test(texts) }
  } }
  P['C07-08'] = { run: async h => {
    const a = await after(h, 'C07-08')
    const c1 = await h.find('右侧环绕', 0, a)
    const fl = () => h.ev(p => { const $p = window.classicEditor.editorValue.state.pm.doc.resolve(p); for (let d = $p.depth; d > 0; d--) if ($p.node(d).type.name === 'wordTable') return JSON.stringify($p.node(d).attrs.floating) }, c1.from + 1)
    const f0 = await fl(), x0 = (await h.coords(c1.from)).left
    await ctxItem(h, c1.from + 1, '选择范围', '选择单元格')
    const d = await params(h, '布局')
    await pick(h, d, '水平对齐', '居中')
    await h.esc()
    return { f0, f1: await fl(), x0, x1: (await h.coords(c1.from)).left }
  } }
  P['C07-09'] = { run: async h => {
    const a = await after(h, 'C07-09')
    const c1 = await h.find('四边无边框', 0, a)
    const b0 = await cellAttrs(h, c1.from + 1)
    await ctxItem(h, c1.from + 1, '选择范围', '选择单元格')
    const p = await borderPanel(h)
    await h.pickColor(p.locator('button[aria-label="边框颜色"]').first(), '#E5484D')
    const p2 = await borderPanel(h)
    await p2.locator('button[aria-label="全部边框"]').click(); await h.page.waitForTimeout(600)
    await h.esc()
    await ctxItem(h, c1.from + 1, '选择范围', '选择单元格')
    await h.pickColor(tb(h)('选择单元格底色'), '#F5B942')
    await h.esc()
    return { b0, b1: await cellAttrs(h, c1.from + 1) }
  } }
  P['C07-10'] = { run: async h => {
    const a = await after(h, 'C07-10')
    const c1 = await h.find('居中', 0, (await h.find('居中：', 0, a)).to)
    const ta = p => h.ev(p => { const $p = window.classicEditor.editorValue.state.pm.doc.resolve(p); for (let d = $p.depth; d > 0; d--) if ($p.node(d).type.name === 'wordTable') { const t = $p.node(d); return JSON.stringify({ al: t.attrs.alignment, ind: t.attrs.tableIndent }) } }, p)
    const t0 = await ta(c1.from + 1)
    await ctxItem(h, c1.from + 1, '选择范围', '选择单元格')
    await tb(h)('表格整体对齐').click(); await h.page.waitForTimeout(400); await h.option('表格右对齐')
    await h.esc()
    const t1 = await ta(c1.from + 1)
    const c2 = await h.find('左缩进', 0, (await h.find('左对齐并左缩进', 0, a)).to)
    const i0 = await ta(c2.from + 1)
    await ctxItem(h, c2.from + 1, '选择范围', '选择单元格')
    const d = await params(h, '表格')
    await pick(h, d, '左缩进', '指定值')
    await h.fill(d.locator('input[aria-label="左缩进"]'), 2, 'Tab')
    await d.getByRole('button', { name: '应用表格设置' }).click(); await h.page.waitForTimeout(600)
    await h.esc()
    return { t0, t1, i0, i1: await ta(c2.from + 1) }
  } }
  P['C07-11'] = { run: async h => {
    const a = await after(h, 'C07-11')
    const c1 = await h.find('1-3', 0, a)
    await ctxItem(h, c1.from + 1, '插入行或列', '在右侧插入列')
    await h.page.keyboard.insertText('新列'); await h.page.waitForTimeout(400)
    const t1 = (await tableAt(h, c1.from + 1)).rows
    // 删除单个单元格：右键“删除行、列或表格”只有删除行/列/表格
    await h.context((await h.find('4-2', 0, a)).from + 1)
    await h.page.getByRole('menuitem', { name: '删除行、列或表格', exact: true }).first().hover(); await h.page.waitForTimeout(400)
    const del = await h.visible()
    await h.esc(); await h.esc()
    return { t1, del: del.join(' ').match(/删除行 删除列 删除表格|删除单元格/g) }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C07-01', '可编辑', '右键“取消合并单元格”拆开横向合并格，再拖选两格后用表格工具条“合并单元格”合并，结构正确。')
  G('C07-02', '可编辑', '右键“插入行或列 → 在下方插入行”在标题行下插入新行，选中首行后经“更多表格操作 → 重复标题行”可开关。')
  G('C07-03', '可编辑', '选中行后经“更多表格操作 → 允许跨页断行”开关，分页随之变化（14 页 ↔ 13 页）。')
  G('C07-04', '可编辑', '在嵌套表格单元格中输入文字，并用右键“在下方插入行”给嵌套表格加行，外层表格不受影响。')
  G('C07-05', '部分', '斜线表头文字可改、“选择边框位置 → 清除斜线”可删斜线，但点右对齐文字末尾会变成单元格选区，改后文字被单元格右边界裁切。')
  G('C07-06', '可编辑', '“表格设置 → 单元格”改左边距为 1 cm，“单元格垂直对齐”菜单改为底端对齐与竖排，结果正确。')
  G('C07-07', '部分', '悬停列边界出现手柄可拖动改列宽，但表格设置与菜单中没有“根据内容调整”入口。')
  G('C07-08', '不可用', '浮动表格显示为左侧行内表格且正文不环绕，“表格设置 → 布局”改水平对齐后画面不变，也无法拖动定位。')
  G('C07-09', '可编辑', '选中单元格后经“选择边框位置”改边框颜色并应用全部边框，“单元格底色”改为黄色，结果正确。')
  G('C07-10', '可编辑', '“表格整体对齐”改为表格右对齐，“表格设置 → 表格 → 左缩进”改为 2 cm，结果正确。')
  G('C07-11', '部分', '右键“在右侧插入列”可在不规则表格中插列，但没有删除单个单元格的入口（只能删行、列或整表）。')
}
// ---- C08 图片与绘图 ----
{
  const P = PROBES
  const after = async (h, id) => (await h.find(id + ' ')).from
  const SURF = '.qk-object-action-surface:visible'
  /** 当前选中对象的屏幕矩形：对象操作面板居中贴在对象下方约 9px，尺寸取自对象的 extent（CSS 像素）。 */
  const objRect = async h => {
    const sb = await h.page.locator(SURF).first().boundingBox().catch(() => null)
    const e = await h.ev(() => { const s = window.classicEditor.editorValue.state.pm.selection; return s.node?.attrs?.drawing?.extent ?? null })
    if (!sb || !e) return null
    const cx = sb.x + sb.width / 2, bottom = sb.y - 9
    return { x: cx - e.width / 2, y: bottom - e.height, width: e.width, height: e.height }
  }
  /** 单击屏幕点并核对是否选中了预期位置的对象。 */
  const clickObj = async (h, x, y, pos) => {
    await h.page.mouse.click(x, y); await h.page.waitForTimeout(600)
    const s = await h.sel()
    return s[2] === 'NodeSelection' && (pos == null || s[0] === pos)
  }
  /** 对象操作面板上的按钮。 */
  const surfBtn = (h, label) => h.page.locator(`${SURF} button[aria-label="${label}"]`).first()
  /** 拖动：按下点到偏移。 */
  const drag = async (h, x, y, dx, dy, steps = 12) => {
    await h.page.mouse.move(x, y); await h.page.waitForTimeout(200); await h.page.mouse.down(); await h.page.waitForTimeout(100)
    for (let i = 1; i <= steps; i++) { await h.page.mouse.move(x + dx * i / steps, y + dy * i / steps); await h.page.waitForTimeout(40) }
    await h.page.mouse.up(); await h.page.waitForTimeout(800)
  }
  /** 位置处对象节点的 drawing 摘要（只读）。 */
  const drawingAt = (h, pos, keys) => h.ev(([pos, keys]) => { const n = window.classicEditor.editorValue.state.pm.doc.nodeAt(pos); if (!n) return null; const d = n.attrs.drawing; return JSON.stringify(keys ? Object.fromEntries(keys.map(k => [k, k.split('.').reduce((o, p) => o?.[p], d)])) : d).slice(0, 900) }, [pos, keys])
  /** 文档中第 n 个对象锚点的位置（不含故事区）。 */
  const objPos = (h, from, n = 0) => h.ev(([from, n]) => { const d = window.classicEditor.editorValue.state.pm.doc; const o = []; d.nodesBetween(from, d.content.size, (x, p) => { if (x.type.name === 'wordStoryStore') return false; if (x.type.name === 'wordFloatingObjectAnchor') o.push(p) }); return o[n] }, [from, n])
  /** 锚点节点的定位与环绕属性（只读）。 */
  const anchorAt = (h, pos) => h.ev(pos => { const a = window.classicEditor.editorValue.state.pm.doc.nodeAt(pos)?.attrs; return a && JSON.stringify({ layout: a.layoutMode, h: a.horizontalPosition, v: a.verticalPosition, wrap: a.wrap?.mode, paint: a.paintOrder }) }, pos)
  P['C08-01'] = { run: async h => {
    const a = await after(h, 'C08-01')
    const pos = await objPos(h, a, 1)
    const ext = () => drawingAt(h, pos, ['extent', 'picture.source.assetId'])
    const e0 = await ext()
    await h.esc(); await h.reveal(pos, 500)
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    // 嵌入图片的右下角在行尾坐标、基线上方约 4px
    await clickObj(h, (c.left + c2.left) / 2, c.bottom - 60, pos)
    await drag(h, c2.left - 1, c.bottom - 5, -50, -38)
    const e1 = await ext()
    const c3 = await h.coords(pos + 1)
    await clickObj(h, (c.left + c3.left) / 2, c.bottom - 60, pos)
    const [fc] = await Promise.all([h.page.waitForEvent('filechooser', { timeout: 5000 }).catch(() => null), surfBtn(h, '替换图片').click()])
    if (fc) { await fc.setFiles('.work/edit/classic/replace.png'); await h.page.waitForTimeout(1500) }
    return { e0, e1, e2: await ext() }
  } }
  P['C08-02'] = { run: async h => {
    const a = await after(h, 'C08-02')
    const pos = await objPos(h, a, 0)
    const pl = () => anchorAt(h, pos)
    const p0 = await pl()
    await h.esc(); await h.reveal(pos + 2, 600)
    const t = await h.coords(pos + 2)
    const ok = await clickObj(h, t.left - 73, t.top + 43, pos)
    await surfBtn(h, '文字环绕').click(); await h.page.waitForTimeout(400)
    await h.option('上下型')
    await h.esc()
    const p1 = await pl()
    const t1 = await h.coords(pos + 2)
    // 拖动对象：重新选中后从对象中心向右下拖动
    await h.reveal(pos + 2, 600)
    const t2 = await h.coords(pos + 2)
    const ok2 = await clickObj(h, t2.left + 60, t2.top - 70, pos)
    await drag(h, t2.left + 60, t2.top - 70, 220, 30)
    return { ok, ok2, p0, p1, p2: await pl(), textStart: [t.left, t1.left] }
  } }
  /** 单击行内对象（位置的行框底部上方 8px、对象水平中点）。 */
  const clickInline = async (h, pos) => {
    await h.esc(); await h.esc(); await h.reveal(pos, 500)
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    return clickObj(h, (c.left + c2.left) / 2, c.bottom - 8, pos)
  }
  /** 当前对象工具条（形状、文本框）。 */
  const shapeBtn = (h, label) => h.page.locator(`[role=toolbar]:has(button[aria-label="轮廓线型"]) button[aria-label="${label}"]`).first()
  /** 打开对象工具条上的下拉并返回可见弹层。 */
  const popup = async (h, btn) => { await btn.click(); await h.page.waitForTimeout(500); return h.page.locator('[data-part=content]:visible,[role=menu]:visible,[role=dialog]:visible').last() }
  P['C08-03'] = { run: async h => {
    const a = await after(h, 'C08-03')
    const pos = await objPos(h, a, 0)
    await h.esc(); await h.reveal(a, 150)
    const c = await h.coords(a)
    // 页面基准文本框位于本页底部左侧，单击其左边框选中
    const ok = await clickObj(h, c.left - 56, c.top + 850, pos)
    const p0 = await anchorAt(h, pos)
    await shapeBtn(h, '文字环绕').click(); await h.page.waitForTimeout(400); await h.option('随文字移动'); await h.esc()
    await h.reveal(a, 150)
    const c2 = await h.coords(a)
    await clickObj(h, c2.left - 56, c2.top + 850, pos)
    await drag(h, c2.left - 56, c2.top + 850, 150, -80, 20)
    return { ok, p0, p1: await anchorAt(h, pos), move: await h.ev(p => window.classicEditor.editorValue.state.pm.doc.nodeAt(p).attrs.anchorMovement, pos) }
  } }
  P['C08-04'] = { run: async h => {
    const a = await after(h, 'C08-04')
    const crop = await objPos(h, a, 1), rot = await objPos(h, a, 2)
    const t = p => drawingAt(h, p, ['transform', 'picture.crop'])
    const c0 = await t(crop)
    await clickInline(h, crop)
    await surfBtn(h, '裁剪图片').click(); await h.page.waitForTimeout(600)
    const dlg = h.page.locator('[role=dialog]:visible').filter({ hasText: '调整裁剪框' }).last()
    await dlg.locator('button[aria-label="裁剪比例"]').click(); await h.page.waitForTimeout(300); await h.option('16:9')
    await dlg.getByRole('button', { name: '应用', exact: true }).click(); await h.page.waitForTimeout(800)
    const c1 = await t(crop)
    const r0 = await t(rot)
    await clickInline(h, rot)
    await surfBtn(h, '旋转与翻转').click(); await h.page.waitForTimeout(500)
    const pop = h.page.locator('[data-part=content]:visible').filter({ hasText: '旋转角度' }).last()
    await h.fill(pop.locator('input[aria-label="旋转角度（°）"]'), 45)
    if (!(await pop.isVisible())) { await clickInline(h, rot); await surfBtn(h, '旋转与翻转').click(); await h.page.waitForTimeout(500) }
    await h.page.locator('[data-part=content]:visible').filter({ hasText: '旋转角度' }).last().getByText('水平翻转', { exact: true }).click(); await h.page.waitForTimeout(600)
    await h.esc()
    return { c0, c1, r0, r1: await t(rot) }
  } }
  P['C08-05'] = { run: async h => {
    const a = await after(h, 'C08-05')
    const pos = await objPos(h, a, 0)
    const ap = () => drawingAt(h, pos, ['appearance'])
    const s0 = await ap()
    await clickInline(h, pos)
    await h.pickColor(shapeBtn(h, '选择形状填充'), '#46A758')
    await clickInline(h, pos)
    const pop = await popup(h, shapeBtn(h, '轮廓线型'))
    await pop.getByText('虚线', { exact: true }).last().click(); await h.page.waitForTimeout(500)
    await h.esc()
    await clickInline(h, pos)
    await shapeBtn(h, '编辑文字').click(); await h.page.waitForTimeout(500)
    await h.page.keyboard.insertText('形状文字'); await h.page.waitForTimeout(500)
    await h.esc()
    return { s0, s1: await ap(), text: await h.find('形状文字'), body: await drawingAt(h, pos, ['textBody']) }
  } }
  P['C08-06'] = { run: async h => {
    const a = await after(h, 'C08-06')
    const pos = await objPos(h, a, 1)
    const ap = () => drawingAt(h, pos, ['appearance.stroke', 'shape.arrows', 'arrows', 'lineEnds'])
    const s0 = await ap()
    await clickInline(h, pos)
    await h.pickColor(shapeBtn(h, '选择形状轮廓'), '#3E63DD')
    await clickInline(h, pos)
    const pop = await popup(h, shapeBtn(h, '轮廓线型'))
    const arrow = /箭头/.test(await pop.innerText())
    await h.esc()
    return { s0, s1: await ap(), arrowEntry: arrow }
  } }
  P['C08-07'] = { run: async h => {
    const a = await after(h, 'C08-07')
    const pos = await objPos(h, a, 0)
    const ok = await clickInline(h, pos)
    const surface = await h.page.locator(`${SURF} button`).count()
    // 右键查找“取消组合”
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    await h.page.mouse.click((c.left + c2.left) / 2, c.bottom - 8, { button: 'right' }); await h.page.waitForTimeout(500)
    const menu = (await h.visible()).join(' ')
    await h.esc()
    return { ok, surface, ungroup: /取消组合|组合/.test(menu), menu: menu.slice(0, 200) }
  } }
  P['C08-08'] = { run: async h => {
    const a = await after(h, 'C08-08')
    const pos = await objPos(h, a, 1)
    const ap = () => drawingAt(h, pos, ['appearance.stroke'])
    const s0 = await ap()
    await clickInline(h, pos)
    await shapeBtn(h, '编辑文字').click(); await h.page.waitForTimeout(500)
    await h.page.keyboard.press('End'); await h.page.keyboard.insertText('（框内新增）'); await h.page.waitForTimeout(500)
    await h.esc()
    await clickInline(h, pos)
    await h.pickColor(shapeBtn(h, '选择形状轮廓'), '#E5484D')
    return { s0, s1: await ap(), text: await h.find('（框内新增）') }
  } }
  /** 点选嵌入对象并记录可用入口（右键与双击）。 */
  const probeEmbedded = async (h, pos) => {
    const ok = await clickInline(h, pos)
    const surface = await h.page.locator(`${SURF} button`).count()
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    await h.page.mouse.dblclick((c.left + c2.left) / 2, c.bottom - 8); await h.page.waitForTimeout(600)
    const dbl = await h.sel()
    const dialogs = (await h.visible()).join(' ').slice(0, 200)
    await h.esc()
    return { ok, surface, dbl, dialogs }
  }
  P['C08-09'] = { run: async h => probeEmbedded(h, await objPos(h, await after(h, 'C08-09'), 0)) }
  P['C08-10'] = { run: async h => {
    const a = await after(h, 'C08-10')
    const pos = await objPos(h, a, 0)
    const ap = () => drawingAt(h, pos, ['appearance.fill'])
    const s0 = await ap()
    await clickInline(h, pos)
    await shapeBtn(h, '编辑文字').click(); await h.page.waitForTimeout(500)
    await h.page.keyboard.press('End'); await h.page.keyboard.insertText('新'); await h.page.waitForTimeout(500)
    await h.esc()
    await clickInline(h, pos)
    await h.pickColor(shapeBtn(h, '选择形状填充'), '#46A758')
    return { s0, s1: await ap(), text: await h.find('渐变艺术字新'), runFill: await h.marksOf('渐变艺术字') }
  } }
  P['C08-11'] = { run: async h => probeEmbedded(h, await objPos(h, await after(h, 'C08-11'), 0)) }
  P['C08-12'] = { run: async h => {
    const a = await after(h, 'C08-12')
    const pos = await objPos(h, a, 0)
    const ap = () => drawingAt(h, pos, ['appearance.fill'])
    const s0 = await ap()
    // VML 矩形是锚定的文本框：单击其所在行的左侧边框
    await h.esc(); await h.reveal(pos, 500)
    const c = await h.coords(pos)
    const ok = await clickObj(h, c.left + 2, c.bottom - 8, pos)
    if (ok) await h.pickColor(shapeBtn(h, '选择形状填充'), '#F5B942')
    return { ok, s0, s1: await ap() }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C08-01', '可编辑', '选中嵌入图片拖动右下角缩放，再经图片操作面板“替换图片”换成新图片，结果正确。')
  G('C08-02', '部分', '“文字环绕”可把四周型改为上下型且正文重排，但拖动四周型或上下型图片放手后回到原位，只有浮于文字上方的图片能拖动。')
  G('C08-03', '受损', '可拖动文本框改水平偏移，但没有定位基准入口；在页面定位的文本框上选“随文字移动”后导出 DOCX 报错失败（move-with-text 不能两轴都相对页面）。')
  G('C08-04', '可编辑', '图片操作面板“裁剪图片”按 16:9 改裁剪范围，“旋转与翻转”改角度为 45° 并水平翻转，结果正确。')
  G('C08-05', '可编辑', '选中形状后用工具条改填充色与虚线线型，“编辑文字”在形状内输入文字，结果正确。')
  G('C08-06', '部分', '可用“形状轮廓”改曲线颜色，但轮廓线型中没有箭头样式入口。')
  G('C08-07', '仅保留', '组合对象可选中，但右键与工具条都没有取消组合、选中子对象或重新组合的入口。')
  G('C08-08', '可编辑', '“编辑文字”在文本框中输入文字，“形状轮廓”改边框颜色，结果正确。')
  G('C08-09', '仅保留', 'SmartArt 只能整体选中，无操作工具条，双击也不能进入文字编辑或增加节点。')
  G('C08-10', '部分', '“编辑文字”可修改艺术字文字，但“形状填充”只改文本框底色，没有修改艺术字文字填充（渐变）的入口。')
  G('C08-11', '仅保留', '绘图画布只能整体选中，无工具条，双击也不能选中其中的形状移动。')
  G('C08-12', '部分', '单击 VML 矩形可用“形状填充”改色，但 VML 椭圆与三角形只显示“已保留的图形”占位，无法修改。')
}
// ---- C09 图表 ----
{
  const P = PROBES
  const after = async (h, id) => (await h.find(id + ' ')).from
  /** 第 n 个图表锚点位置。 */
  const chartPos = (h, from, n = 0) => h.ev(([from, n]) => { const d = window.classicEditor.editorValue.state.pm.doc; const o = []; d.nodesBetween(from, d.content.size, (x, p) => { if (x.type.name === 'wordStoryStore') return false; if (x.type.name === 'wordFloatingObjectAnchor') o.push(p) }); return o[n] }, [from, n])
  /** 单击图表，在对象操作面板点“编辑图表数据”，返回编辑对话框。 */
  const openChart = async (h, pos) => {
    await h.esc(); await h.esc(); await h.reveal(pos, 600)
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    await h.page.mouse.click((c.left + c2.left) / 2, c.bottom - 30); await h.page.waitForTimeout(600)
    await h.page.locator('.qk-object-action-surface:visible button[aria-label="编辑图表数据"]').first().click(); await h.page.waitForTimeout(1500)
    return h.page.locator('[role=dialog]:visible').filter({ hasText: /编辑(原生)?图表/ }).last()
  }
  /** 双击数据网格中文字为 from 的单元格改成 to。 */
  const editCell = async (h, dlg, from, to) => {
    await dlg.locator('[role=gridcell]').filter({ hasText: new RegExp('^' + from + '$') }).first().dblclick(); await h.page.waitForTimeout(400)
    await h.page.keyboard.press('Meta+a'); await h.page.keyboard.type(String(to)); await h.page.keyboard.press('Enter'); await h.page.waitForTimeout(500)
  }
  /** 对话框中可见的字段名称（用于确认是否有标题、颜色、标签、坐标轴入口）。 */
  const fields = dlg => dlg.evaluate(e => e.innerText.replace(/\s+/g, ' ').slice(0, 400))
  /** 图表节点中包含某个数值的片段（只读）。 */
  const hasValue = (h, pos, v) => h.ev(([pos, v]) => JSON.stringify(window.classicEditor.editorValue.state.pm.doc.nodeAt(pos).attrs).includes(String(v)), [pos, v])
  P['C09-01'] = { run: async h => {
    const pos = await chartPos(h, await after(h, 'C09-01'), 0)
    const dlg = await openChart(h, pos)
    const f = await fields(dlg)
    await editCell(h, dlg, '120', 300)
    await dlg.getByRole('button', { name: '应用', exact: true }).click(); await h.page.waitForTimeout(1500)
    const again = await fields(await openChart(h, pos))
    await h.page.keyboard.press('Escape'); await h.page.waitForTimeout(300)
    return { title: /图表标题/.test(f), has300: / 300 /.test(again), f }
  } }
  P['C09-02'] = { run: async h => {
    const pos = await chartPos(h, await after(h, 'C09-02'), 0)
    const dlg = await openChart(h, pos)
    const f = await fields(dlg)
    await h.page.keyboard.press('Escape'); await h.page.waitForTimeout(300)
    const cancel = dlg.getByRole('button', { name: '取消', exact: true }); if (await cancel.isVisible().catch(() => false)) await cancel.click()
    return { color: /颜色|配色|标记/.test(f), f }
  } }
  P['C09-03'] = { run: async h => {
    const pos = await chartPos(h, await after(h, 'C09-03'), 0)
    const dlg = await openChart(h, pos)
    const f = await fields(dlg)
    const first = (await dlg.locator('[role=gridcell]').allInnerTexts()).filter(t => /^\d+(\.\d+)?$/.test(t.trim()))[0]
    await editCell(h, dlg, first, 77)
    await dlg.getByRole('button', { name: '应用', exact: true }).click(); await h.page.waitForTimeout(1500)
    return { first, labels: /数据标签/.test(f), has77: await hasValue(h, pos, 77), f }
  } }
  P['C09-04'] = { run: async h => {
    const pos = await chartPos(h, await after(h, 'C09-04'), 0)
    const dlg = await openChart(h, pos)
    const f = await fields(dlg)
    await h.page.keyboard.press('Escape'); await h.page.waitForTimeout(300)
    const cancel = dlg.getByRole('button', { name: '取消', exact: true }); if (await cancel.isVisible().catch(() => false)) await cancel.click()
    return { axis: /坐标轴|数值轴|最小|最大/.test(f), f }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C09-01', '部分', '选中图表后“编辑图表数据”可修改数值且图形随之更新，但原生柱形图的编辑框没有图表标题入口。')
  G('C09-02', '仅保留', '“编辑图表数据”只能改分类、数值与系列名称，没有修改折线系列颜色与数据标记的入口。')
  G('C09-03', '部分', '“编辑图表数据”可修改饼图扇区的值，但没有数据标签设置入口。')
  G('C09-04', '仅保留', '散点图“编辑图表数据”可改坐标数据与标题，但没有修改坐标轴范围的入口。')
}
// ---- C10 域与引用 ----
{
  const P = PROBES
  const after = async (h, id) => (await h.find(id + ' ')).from
  /** 插入 → 引用 → 某项，返回打开的对话框。 */
  const refMenu = async (h, item) => {
    await h.tab('插入'); await h.btn('引用').click(); await h.page.waitForTimeout(400)
    await h.page.getByRole('menuitem', { name: item, exact: true }).first().click(); await h.page.waitForTimeout(800)
    return h.page.locator('[role=dialog]:visible').last()
  }
  /** 对话框内下拉选择（按触发器 aria-label 或可见文字）。 */
  const dlgPick = async (h, dlg, label, option) => { await dlg.locator(`[aria-label="${label}"]`).first().click(); await h.page.waitForTimeout(400); await h.option(option) }
  /** 双击域原子，打开“编辑域”对话框。 */
  const openField = async (h, pos) => {
    await h.esc(); await h.esc(); await h.reveal(pos, 500)
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    await h.page.mouse.dblclick((c.left + c2.left) / 2, (c.top + c.bottom) / 2); await h.page.waitForTimeout(800)
    return h.page.locator('[role=dialog]:visible').filter({ hasText: /编辑域|域信息/ }).last()
  }
  /** 段落中的域摘要（只读）。 */
  const fieldsIn = (h, from, to) => h.ev(([from, to]) => { const o = []; window.classicEditor.editorValue.state.pm.doc.nodesBetween(from, to, (n, p) => { if (n.type.name === 'wordField') o.push(p + ' ' + n.attrs.instruction + ' => ' + n.attrs.cachedValue) }); return o }, [from, to])
  /** 文字所在段落的域（只读）。 */
  const paraFields = async (h, text, after = 0) => { const r = await h.find(text, 0, after); return r && h.ev(p => { const n = window.classicEditor.editorValue.state.pm.doc.resolve(p).parent; const o = []; n.forEach(c => { if (c.type.name === 'wordField') o.push(c.attrs.instruction + '=>' + c.attrs.cachedValue) }); return o }, r.from) }
  /** 文字所在段落全文（只读）。 */
  const paraText = async (h, text, after = 0) => { const r = await h.find(text, 0, after); return r && h.ev(p => window.classicEditor.editorValue.state.pm.doc.resolve(p).parent.textContent, r.from) }
  P['C10-01'] = { run: async h => {
    const a = await after(h, 'C10-01')
    const r = await h.find('编辑要点：在本页末尾新增一个二级标题', 0, a)
    await h.esc(); await h.caret(r.from + 2); await h.page.keyboard.press('End')
    await h.page.keyboard.press('Enter'); await h.page.keyboard.insertText('新增小节')
    await h.tab('开始')
    await h.page.locator('[aria-label="段落样式"]:visible').first().click(); await h.page.waitForTimeout(300)
    await h.option('标题 2'); await h.page.waitForTimeout(600)
    // 光标放回目录内，用“目录”面板更新
    await h.caret(a + 40)
    const dlg = await refMenu(h, '目录')
    await dlg.getByRole('button', { name: '更新目录' }).last().click(); await h.page.waitForTimeout(1500)
    const toc = await h.ev(a => { const d = window.classicEditor.editorValue.state.pm.doc; return d.textBetween(a, a + 400, '|') }, a)
    return { toc: toc.slice(0, 300), hasNew: /新增小节/.test(toc) }
  } }
  P['C10-02'] = { run: async h => {
    const a = await after(h, 'C10-02')
    const seq0 = await fieldsIn(h, a, a + 300)
    const r = await h.find('钢材', 0, a)
    await h.esc(); await h.caret(r.from + 1)
    const dlg = await refMenu(h, '题注')
    const lab = dlg.locator('input[placeholder="搜索或选择"]').first()
    await lab.click(); await lab.fill(''); await h.page.waitForTimeout(300); await h.option(/^表$/)
    await h.page.waitForTimeout(300)
    const txt = dlg.locator('input').filter({ hasNot: h.page.locator('xx') })
    const inputs = await dlg.evaluate(e => [...e.querySelectorAll('input')].map(i => (i.getAttribute('aria-label') || i.placeholder) + '=' + i.value).join('|'))
    const cap = dlg.locator('input[placeholder="请输入题注文字"]').first()
    if (await cap.count()) { await cap.click(); await h.page.keyboard.insertText('新增表格') }
    await dlg.getByRole('button', { name: '插入', exact: true }).click(); await h.page.waitForTimeout(1200)
    return { inputs, seq0, seq1: await fieldsIn(h, a, a + 400) }
  } }
  P['C10-03'] = { run: async h => {
    const a = await after(h, 'C10-03')
    const r = await h.find('所有引用均为 REF 或 PAGEREF 域', 0, a)
    await h.esc(); await h.caret(r.from + 2); await h.page.keyboard.press('End')
    await h.page.keyboard.insertText('新增引用：')
    const dlg = await refMenu(h, '交叉引用')
    const before = await dlg.innerText()
    await dlg.locator('input[role=combobox]').first().click(); await h.page.waitForTimeout(400); await h.option(/范围$/)
    await dlg.getByRole('button', { name: '插入', exact: true }).click(); await h.page.waitForTimeout(1200)
    const p1 = await paraFields(h, '新增引用：', a)
    // 修改被引标题“范围”为“适用范围”
    const t = await h.find('范围', 0, (await h.find('目的', 1)).to)
    await h.caret(t.from); await h.page.keyboard.insertText('适用'); await h.page.waitForTimeout(1500)
    return { p1, p2: await paraFields(h, '新增引用：', a) }
  } }
  /** 光标处链接标记（只读）。 */
  const linkAt = async (h, text, after) => { const m = await h.marksOf(text, 0, after); return JSON.stringify(m?.link ?? m?.hyperlink ?? Object.keys(m || {})) }
  P['C10-04'] = { run: async h => {
    const a = await after(h, 'C10-04')
    const r = await h.find('https://example.com/', 0, a)
    const l0 = await linkAt(h, 'https://example.com/', a)
    await h.esc(); await h.caret(r.from + 3)
    await h.page.keyboard.press('Meta+k'); await h.page.waitForTimeout(800)
    let dlg = h.page.locator('[role=dialog]:visible').filter({ hasText: '编辑链接' }).last()
    await h.fill(dlg.locator('input[placeholder*="#书签"]'), 'https://example.net/changed', 'Tab')
    await dlg.getByRole('button', { name: '应用', exact: true }).click(); await h.page.waitForTimeout(800)
    const l1 = await linkAt(h, 'https://example.com/', a)
    // 新增书签
    await h.esc(); await h.selText('超链接与书签需要在导出后保持可点击', 0, a)
    await h.tab('插入'); await h.btn('书签').click(); await h.page.waitForTimeout(800)
    const side = h.page.locator('.qk-classic-editor__sidebar--right:visible').last()
    await h.fill(side.locator('input').first(), '新书签', 'Tab')
    await side.getByRole('button', { name: '添加', exact: true }).click(); await h.page.waitForTimeout(800)
    const marks = await h.ev(() => { const o = []; window.classicEditor.editorValue.state.pm.doc.descendants(n => { if (n.type.name === 'wordBookmarkStart') o.push(n.attrs.name) }); return o })
    await h.closeInspector()
    // 链接到新书签
    await h.esc(); await h.selText('这里是书签的位置', 0, a)
    await h.page.keyboard.press('Meta+k'); await h.page.waitForTimeout(800)
    dlg = h.page.locator('[role=dialog]:visible').filter({ hasText: '插入链接' }).last()
    await dlg.getByText('书签', { exact: true }).click(); await h.page.waitForTimeout(500)
    const bmUi = await dlg.evaluate(e => e.innerText.replace(/\s+/g, ' ').slice(0, 200))
    await dlg.locator('[aria-label="选择书签"]').click(); await h.page.waitForTimeout(400); await h.option(/新书签/)
    await dlg.getByRole('button', { name: '插入', exact: true }).click(); await h.page.waitForTimeout(800)
    return { l0, l1, marks, bmUi, l2: await linkAt(h, '这里是书签的位置', a) }
  } }
  /** 第一个指令以 prefix 开头的域位置（只读）。 */
  const fieldPos = (h, prefix, from = 0) => h.ev(([prefix, from]) => { let o = null; window.classicEditor.editorValue.state.pm.doc.nodesBetween(from, window.classicEditor.editorValue.state.pm.doc.content.size, (n, p) => { if (o == null && n.type.name === 'wordField' && n.attrs.instruction.trim().startsWith(prefix)) o = p }); return o }, [prefix, from])
  /** 域节点的结果值（只读）。 */
  const fieldVal = (h, pos) => h.ev(p => window.classicEditor.editorValue.state.pm.doc.nodeAt(p)?.attrs.cachedValue, pos)
  P['C10-05'] = { run: async h => {
    const a = await after(h, 'C10-05')
    const dp = await fieldPos(h, 'DATE', a)
    const d0 = await fieldVal(h, dp)
    let dlg = await openField(h, dp)
    await dlg.getByRole('button', { name: '更新此域' }).click(); await h.page.waitForTimeout(800)
    await h.esc()
    const d1 = await fieldVal(h, dp)
    const tp = await fieldPos(h, 'TITLE', a)
    const t0 = await fieldVal(h, tp)
    dlg = await openField(h, tp)
    const inputs = await dlg.evaluate(e => [...e.querySelectorAll('input')].map(i => (i.getAttribute('aria-label') || i.placeholder) + '=' + i.value).join('|'))
    const prop = dlg.locator('input[placeholder*="属性值"], input[aria-label*="属性值"]').first()
    if (await prop.count()) await h.fill(prop, '新的文档标题', 'Tab')
    else { const all = dlg.locator('input[type=text]:not([role=combobox])'); await h.fill(all.last(), '新的文档标题', 'Tab') }
    await dlg.getByRole('button', { name: '应用', exact: true }).click(); await h.page.waitForTimeout(800)
    return { d0, d1, t0, inputs, t1: await fieldVal(h, tp) }
  } }
  P['C10-06'] = { run: async h => {
    const a = await after(h, 'C10-06')
    const sp = await fieldPos(h, '=SUM(ABOVE)', a)
    const s0 = await fieldVal(h, sp)
    const r = await h.find('1200', 0, a + 60)
    await h.esc(); await h.caret(r.from + 1); await h.page.keyboard.press('Home')
    await h.page.keyboard.press('Shift+End'); await h.page.keyboard.insertText('2200'); await h.page.waitForTimeout(1000)
    const s1 = await fieldVal(h, sp)
    const dlg = await openField(h, sp)
    const upd = dlg.getByRole('button', { name: '更新此域' })
    const updDisabled = await upd.isDisabled().catch(() => null)
    if (!updDisabled) { await upd.click(); await h.page.waitForTimeout(800) }
    await h.esc()
    return { s0, s1, updDisabled, s2: await fieldVal(h, sp), avg: await fieldVal(h, await fieldPos(h, '=AVERAGE', a)) }
  } }
  P['C10-07'] = { run: async h => {
    const a = await after(h, 'C10-07')
    const mp = await fieldPos(h, 'MERGEFIELD 收件人', a)
    const dlg = await openField(h, mp)
    const info = (await dlg.innerText()).replace(/\s+/g, ' ').slice(0, 80)
    await dlg.getByText('高级域代码', { exact: true }).first().click(); await h.page.waitForTimeout(400)
    const ro = await dlg.locator('textarea').first().evaluate(t => t.readOnly || t.disabled).catch(() => null)
    await h.esc()
    await h.tab('视图')
    const view = await h.page.evaluate(() => [...document.querySelectorAll('.qk-classic-editor [role=toolbar] button')].filter(e => e.offsetParent && e.getBoundingClientRect().y < 110).map(b => b.getAttribute('aria-label') || b.innerText.trim()).join('|'))
    return { info, codeReadOnly: ro, toggle: /域代码/.test(view), view }
  } }
  P['C10-08'] = { run: async h => {
    const a = await after(h, 'C10-08')
    const r = await h.find('编辑要点：在任一页新增 XE 域后更新索引', 0, a)
    await h.esc(); await h.caret(r.from + 3)
    const dlg = await refMenu(h, '域与参数')
    const cats = (await dlg.innerText()).replace(/\s+/g, ' ').slice(0, 200)
    await h.esc()
    const indexField = await h.ev(() => { let o = false; window.classicEditor.editorValue.state.pm.doc.descendants(n => { if (/INDEX/.test(n.attrs?.instruction || n.attrs?.definition?.attrs?.instruction || '')) o = true }); return o })
    return { cats, indexEntry: /索引/.test(cats), indexField }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C10-01', '可编辑', '新增段落并在段落样式框设为“标题 2”，经“插入 → 引用 → 目录 → 更新目录”后目录出现新条目。')
  G('C10-02', '可编辑', '在表格中经“插入 → 引用 → 题注”插入新的“表”题注，后续表题注编号依次加一。')
  G('C10-03', '可编辑', '经“插入 → 引用 → 交叉引用”插入对“1.2 范围”的引用，修改被引标题后引用文字自动更新。')
  G('C10-04', '可编辑', 'Cmd+K“编辑链接”改外部链接地址，“插入 → 书签”新增书签，再用“插入链接 → 书签”把文字链接到它。')
  G('C10-05', '可编辑', '双击 DATE 域在“编辑域”中“更新此域”刷新日期，双击 TITLE 域修改属性值后域结果同步更新。')
  G('C10-06', '可编辑', '把表中 1200 改为 2200 后 SUM 与 AVERAGE 计算域自动更新（2350 → 3350）。')
  G('C10-07', '仅保留', '合并域双击只显示“域信息”，域代码只读不能改域名，视图中也没有切换域代码与域结果的入口。')
  G('C10-08', '仅保留', '索引显示正常，但“域与参数”中没有索引项（XE）类别，也没有更新索引的入口。')
}
// ---- C11 脚注与尾注 ----
{
  const P = PROBES
  const after = async (h, id) => (await h.find(id + ' ')).from
  /** 插入 → 注释 → 菜单项。 */
  const noteMenu = async (h, item) => {
    await h.tab('插入'); await h.btn('注释').click(); await h.page.waitForTimeout(500)
    await h.page.locator('[role=menu]:visible').getByText(item, { exact: true }).click(); await h.page.waitForTimeout(800)
  }
  /** 光标所在段落文字（只读）。 */
  const curPara = h => h.ev(() => { const s = window.classicEditor.editorValue.state.pm.selection; return s.$from.parent.textContent })
  /** 注释引用列表（只读）。 */
  const noteRefs = (h, from, to) => h.ev(([from, to]) => { const o = []; window.classicEditor.editorValue.state.pm.doc.nodesBetween(from, to, (n, p) => { if (n.type.name === 'wordNoteReference') o.push(p + ':' + n.attrs.kind + ':' + n.attrs.noteId) }); return o }, [from, to])
  /** 节的注释设置（只读）。 */
  const noteProps = (h, pos) => h.ev(pos => { const $p = window.classicEditor.editorValue.state.pm.doc.resolve(pos); for (let d = $p.depth; d > 0; d--) { const n = $p.node(d); if (n.type.name === 'wordSection') return JSON.stringify({ f: n.attrs.footnoteNumbering, e: n.attrs.endnoteNumbering }) } }, pos)
  /** 侧栏注释设置面板。 */
  const noteSide = h => h.page.locator('.qk-classic-editor__sidebar--right:visible').filter({ hasText: '编号设置' }).last()
  P['C11-01'] = { run: async h => {
    const a = await after(h, 'C11-01')
    const r = await h.find('第二处引用', 0, a)
    const refs0 = await noteRefs(h, a, a + 700)
    await h.esc(); await h.caret(r.to)
    await noteMenu(h, '脚注')
    await h.page.keyboard.insertText('新增脚注'); await h.page.waitForTimeout(500)
    const inNote = await curPara(h)
    await h.esc(); await h.caret(r.from + 1)
    const p0 = await noteProps(h, r.from)
    await noteMenu(h, '脚注和尾注')
    const side = noteSide(h)
    await side.getByText('脚注', { exact: true }).first().click(); await h.page.waitForTimeout(400)
    await side.locator('[aria-label="编号格式"]').click(); await h.page.waitForTimeout(400); await h.option(/^a, b, c$/)
    await side.getByRole('button', { name: '应用', exact: true }).click(); await h.page.waitForTimeout(800)
    await h.closeInspector()
    return { refs0, refs1: await noteRefs(h, a, a + 700), inNote, p0, p1: await noteProps(h, r.from) }
  } }
  P['C11-02'] = { run: async h => {
    const a = await after(h, 'C11-02')
    const refs = await noteRefs(h, a, a + 1600)
    const pos = Number(refs[0].split(':')[0])
    await h.esc(); await h.reveal(pos, 500)
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    await h.page.mouse.click((c.left + c2.left) / 2, (c.top + c.bottom) / 2); await h.page.waitForTimeout(500)
    await noteMenu(h, '编辑注释')
    await h.page.keyboard.insertText('【已修改】'); await h.page.waitForTimeout(500)
    return { inNote: (await curPara(h)).slice(0, 40), pages: await h.pages() }
  } }
  P['C11-03'] = { run: async h => {
    const a = await after(h, 'C11-03')
    const r = await h.find('第二处尾注引用', 0, a)
    await h.esc(); await h.caret(r.to)
    await noteMenu(h, '尾注')
    await h.page.keyboard.insertText('新增尾注'); await h.page.waitForTimeout(500)
    const inNote = await curPara(h)
    await h.esc(); await h.caret(r.from + 1)
    const p0 = await noteProps(h, r.from)
    await noteMenu(h, '脚注和尾注')
    const side = noteSide(h)
    await side.getByText('尾注', { exact: true }).first().click(); await h.page.waitForTimeout(400)
    const txt = (await side.innerText()).replace(/\s+/g, ' ').slice(0, 300)
    const endPos = () => h.ev(() => window.classicEditor.editorValue.state.pm.doc.attrs.wordEndnotePosition)
    const pos0 = await endPos()
    // 原文件已是节末：先改为文档结尾验证入口生效，再改回节的结尾。
    await side.getByText('文档结尾', { exact: true }).click()
    await side.getByRole('button', { name: '应用', exact: true }).click(); await h.page.waitForTimeout(800)
    const posDoc = await endPos()
    await side.getByText('节的结尾', { exact: true }).click()
    await side.getByRole('button', { name: '应用', exact: true }).click(); await h.page.waitForTimeout(800)
    await h.closeInspector()
    const pos1 = { pos0, posDoc, posSect: await endPos() }
    return { inNote, p0, txt, p1: await noteProps(h, r.from), endnotePosition: pos1, refs: await noteRefs(h, a, a + 400) }
  } }
  P['C11-04'] = { run: async h => {
    const a = await after(h, 'C11-04')
    const refs = await noteRefs(h, a, a + 200)
    const pos = Number(refs[0].split(':')[0])
    await h.esc(); await h.reveal(pos, 500)
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    await h.page.mouse.click((c.left + c2.left) / 2, (c.top + c.bottom) / 2); await h.page.waitForTimeout(500)
    await noteMenu(h, '编辑注释')
    await h.page.keyboard.press('End'); await h.page.keyboard.insertText('（已修改）'); await h.page.waitForTimeout(500)
    return { inNote: await curPara(h) }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C11-01', '可编辑', '在引用后经“插入 → 注释 → 脚注”新增脚注并输入内容，再在“脚注和尾注”侧栏把编号格式改为 a, b, c 并应用，后续脚注重新编号。')
  G('C11-02', '可编辑', '点击长脚注引用后经“插入 → 注释 → 编辑注释”进入脚注正文，修改文字后脚注跨页续排正常。')
  G('C11-03', '可编辑', '经“插入 → 注释 → 尾注”新增尾注，并在“脚注和尾注”侧栏把尾注位置改为“节的结尾”并应用，文档设置随之更新。')
  G('C11-04', '可编辑', '点击脚注引用后经“编辑注释”进入脚注正文并输入新文字，修改生效。')
}
// ---- C12 审阅 ----
{
  const P = PROBES
  const after = async (h, id) => (await h.find(id + ' ')).from
  /** 段落内各文本片段与修订类型（只读）。 */
  const runs = (h, pos) => h.ev(pos => { const o = []; window.classicEditor.editorValue.state.pm.doc.resolve(pos).parent.forEach(n => o.push(n.text + (n.marks.some(m => /Revision/.test(m.type.name)) ? '[' + n.marks.filter(m => /Revision/.test(m.type.name)).map(m => m.attrs.kind + ':' + m.attrs.reviewerName).join(',') + ']' : ''))); return o.join('') }, pos)
  /** 审阅 → 导航对象切到“修订”或“批注”。 */
  const scope = async (h, name) => {
    await h.tab('审阅'); await h.btn('导航对象').click(); await h.page.waitForTimeout(300)
    await h.page.locator('[role=menu]:visible').getByText(name, { exact: true }).click(); await h.page.waitForTimeout(400)
  }
  /** 把光标放进修订文字后点“审阅 → 接受/拒绝当前修订”。 */
  const decide = async (h, pos, accept) => {
    await h.esc(); await h.caret(pos); await scope(h, '修订')
    await h.btn(accept ? '接受当前修订' : '拒绝当前修订').click(); await h.page.waitForTimeout(700)
  }
  /** 表格各行文字（只读）。 */
  const rows = (h, from) => h.ev(f => { let o = null; window.classicEditor.editorValue.state.pm.doc.nodesBetween(f, Math.min(f + 600, window.classicEditor.editorValue.state.pm.doc.content.size), n => { if (!o && n.type.name === 'wordTable') { o = []; n.forEach(r => { const c = []; r.forEach(x => c.push(x.textContent)); o.push(c.join('/')) }) } }); return o }, from)
  /** 批注线程（只读）。 */
  const threads = h => h.ev(() => window.classicEditor.editorValue.state.pm.doc.attrs.wordCommentRegistry.threads.map(t => ({ id: t.id, resolved: t.resolved, messages: t.messages.map(m => m.author) })))
  P['C12-01'] = { run: async h => {
    const a = await after(h, 'C12-01')
    const ins = await h.find('周四', 0, a), del = await h.find('两天', 0, a)
    const before = await runs(h, ins.from)
    await decide(h, ins.from + 1, true)
    await decide(h, del.from + 1, false)
    return { before, after: await runs(h, ins.from) }
  } }
  P['C12-02'] = { run: async h => {
    const a = await after(h, 'C12-02')
    const r = await h.find('这几个字改为加粗', 0, a)
    const before = await runs(h, r.from)
    await decide(h, r.from + 2, true)
    const marks = await h.ev(p => window.classicEditor.editorValue.state.pm.doc.nodeAt(p).marks.map(m => m.type.name), r.from + 2)
    return { before, after: await runs(h, r.from), marks }
  } }
  P['C12-03'] = { run: async h => {
    const a = await after(h, 'C12-03')
    const r = await h.find('丙段：这是被移动的段落', 0, a)
    const order = () => h.ev(([f]) => window.classicEditor.editorValue.state.pm.doc.textBetween(f, f + 90, '|'), [r.from])
    const st = () => h.ev(p => window.classicEditor.editorValue.state.pm.doc.nodeAt(p)?.marks.map(m => m.attrs.kind).join(','), r.from + 2)
    const o0 = await order(), m0 = await st()
    await decide(h, r.from + 2, true)
    // 再试批注与修订面板卡片上的“接受”。
    return { o0, m0, o1: await order(), m1: await st() }
  } }
  P['C12-04'] = { run: async h => {
    const a = await after(h, 'C12-04')
    const r0 = await rows(h, a)
    // 选中整行时“拒绝当前修订”不可用，只能逐格拒绝。
    const t0 = await h.find('新增项目', 0, a)
    for (const w of ['新增项目', '12', '整行插入']) { const t = await h.find(w, 0, t0.from); await decide(h, t.from + 1, false) }
    return { r0, r1: await rows(h, a) }
  } }
  P['C12-05'] = { run: async h => {
    const a = await after(h, 'C12-05')
    const t0 = await threads(h)
    const r = await h.find('本季度销售额', 0, a); await h.esc(); await h.reveal(r.from, 500); await h.caret(r.from + 2)
    await scope(h, '批注')
    // 点击右侧批注卡片展开回复框。
    await h.page.getByText('这里的数据来源需要补充说明。', { exact: true }).click(); await h.page.waitForTimeout(600)
    const ta = h.page.locator('textarea[aria-label="回复"]:visible')
    await ta.fill('已补充数据来源。')
    await ta.locator('xpath=ancestor::*[3]').getByRole('button', { name: '回复', exact: true }).last().click(); await h.page.waitForTimeout(700)
    await h.btn('标为已解决').click(); await h.page.waitForTimeout(700)
    return { t0, t1: await threads(h) }
  } }
  P['C12-06'] = { run: async h => {
    const a = await after(h, 'C12-06')
    const r = await h.find('第一阶段', 0, a)
    const before = await runs(h, r.from)
    await h.esc(); await h.caret(r.from + 1); await scope(h, '修订'); await h.btn('接受选项').click(); await h.page.waitForTimeout(400)
    const acceptMenu = await h.page.locator('[role=menu]:visible').innerText(); await h.esc()
    // 没有按作者接受的入口：只接受审阅者甲在本段的那一处修订。
    await decide(h, r.from + 1, true)
    return { acceptMenu, before, after: await runs(h, r.from) }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C12-01', '可编辑', '光标放进修订后用“审阅 → 接受当前修订”接受“周四”插入、“拒绝当前修订”拒绝“两天”删除，结果正确。')
  G('C12-02', '可编辑', '光标放进加粗格式修订后“审阅 → 接受当前修订”，修订标记消失且加粗保留。')
  G('C12-03', '不可用', '移动修订被拆成普通插入与删除，“接受当前修订”和修订卡片上的接受都没有效果，丙段仍同时留在两处。')
  G('C12-04', '部分', '整行选中时“拒绝当前修订”不可用，只能逐格拒绝插入内容，拒绝后表格留下一个空行而不是删除该行。')
  G('C12-05', '可编辑', '在“批注与修订”面板点开批注卡片输入回复并发送，再用“审阅 → 标为已解决”，线程新增回复并标为已解决。')
  G('C12-06', '部分', '“接受”菜单只有“接受文档中全部修订”，没有按作者筛选或接受的入口，只能逐条找到审阅者甲的修订单独接受。')
}
// ---- C13 公式 ----
{
  const P = PROBES
  const after = async (h, id) => (await h.find(id + ' ')).from
  /** from 之后第 n 个公式节点的位置（只读）。 */
  const mathPos = (h, from, n = 0) => h.ev(([from, n]) => { const d = window.classicEditor.editorValue.state.pm.doc; const o = []; d.nodesBetween(from, d.content.size, (x, p) => { if (x.type.name === 'wordMath') o.push(p) }); return o[n] }, [from, n])
  /** 公式节点的 LaTeX（只读）。 */
  const latexAt = (h, pos) => h.ev(p => window.classicEditor.editorValue.state.pm.doc.nodeAt(p)?.attrs.latex, pos)
  /** 双击公式打开公式编辑器，在“LaTeX 源码（可选）”中改写后确定。 */
  const editMath = async (h, pos, edit) => {
    await h.esc(); await h.reveal(pos, 420)
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    await h.page.mouse.dblclick((c.left + c2.left) / 2, c.bottom - 8); await h.page.waitForTimeout(800)
    const panel = h.page.locator('.qk-math-panel:visible')
    if (!(await panel.count())) {
      const notice = await h.page.getByText(/不兼容当前编辑方案/).locator('xpath=..').allInnerTexts()
      await h.page.getByRole('button', { name: '知道了' }).click().catch(() => {})
      return { opened: false, notice: notice.join(' ').replace(/\s+/g, ' ').slice(0, 120) }
    }
    await panel.getByText('LaTeX 源码（可选）').click(); await h.page.waitForTimeout(300)
    const ta = panel.locator('textarea[aria-label="LaTeX 源码"]')
    const before = await ta.inputValue()
    await ta.fill(edit(before)); await h.page.waitForTimeout(300)
    await panel.getByRole('button', { name: '确定', exact: true }).click(); await h.page.waitForTimeout(800)
    return { opened: true, before, after: await latexAt(h, pos) }
  }
  P['C13-01'] = { run: async h => {
    const a = await after(h, 'C13-01')
    return editMath(h, await mathPos(h, a), s => s.replace('mc', 'mv'))
  } }
  P['C13-02'] = { run: async h => {
    const a = await after(h, 'C13-02')
    const disp = await editMath(h, await mathPos(h, a), s => s.replace('=c^{2}', '=d^{2}'))
    // 编号是制表位后的普通文字：选中“(1)”改为“(3)”。
    const r = await h.find('(1)', 0, a); await h.esc(); await h.select(r.from, r.to)
    await h.page.keyboard.insertText('(3)'); await h.page.waitForTimeout(500)
    const line = await h.ev(p => window.classicEditor.editorValue.state.pm.doc.resolve(p).parent.textContent, r.from)
    return { disp, line }
  } }
  P['C13-03'] = { run: async h => {
    const a = await after(h, 'C13-03')
    const frac = await editMath(h, await mathPos(h, a, 0), s => s.replace('x+1', 'x+2'))
    const rad = await editMath(h, await mathPos(h, a, 1), s => s.replace('\\sqrt{x+y}', '\\sqrt[3]{x+y}'))
    return { frac, rad }
  } }
  P['C13-04'] = { run: async h => {
    const a = await after(h, 'C13-04')
    const matrix = await editMath(h, await mathPos(h, a, 0), s => s.replace('1 & 0 & 2', '1 & 5 & 2'))
    const piecewise = await editMath(h, await mathPos(h, a, 1), s => s)
    return { matrix, piecewise }
  } }
  P['C13-05'] = { run: async h => {
    const a = await after(h, 'C13-05')
    return editMath(h, await mathPos(h, a, 0), s => s.replace('\\int_{0}^{1}', '\\int_{-1}^{2}'))
  } }
  P['C13-06'] = { run: async h => {
    const a = await after(h, 'C13-06')
    const obj = () => h.ev(from => { const d = window.classicEditor.editorValue.state.pm.doc; let o = null; d.nodesBetween(from, d.content.size, (n, p) => { if (!o && n.type.name === 'wordFloatingObjectAnchor') o = p }); return o }, a)
    const p0 = await obj(); const label = await h.find('旧式公式对象：', 0, p0 - 30)
    await h.esc(); await h.reveal(p0, 450)
    const c = await h.coords(p0), c2 = await h.coords(p0 + 1), ct = await h.coords(label.from)
    const x = (c.left + c2.left) / 2, y = c.bottom - 12
    await h.page.mouse.click(x, y); await h.page.waitForTimeout(400)
    const selected = await h.sel()
    await h.page.mouse.dblclick(x, y); await h.page.waitForTimeout(600)
    const dblDialog = await h.page.locator('[role=dialog]:visible').count(); await h.esc()
    // 拖到段首。
    await h.page.mouse.click(x, y); await h.page.waitForTimeout(300)
    await h.page.mouse.move(x, y); await h.page.mouse.down(); await h.page.waitForTimeout(150)
    for (let i = 1; i <= 15; i++) { await h.page.mouse.move(x + (ct.left + 1 - x) * i / 15, y + ((ct.top + ct.bottom) / 2 - y) * i / 15); await h.page.waitForTimeout(30) }
    await h.page.mouse.up(); await h.page.waitForTimeout(700)
    const afterDrag = await obj()
    // 拖动无效时用剪切粘贴移动到段首。
    await h.page.mouse.click(x, y); await h.page.waitForTimeout(300)
    await h.page.keyboard.press('Meta+x'); await h.page.waitForTimeout(500)
    await h.caret(label.from); await h.page.keyboard.press('Meta+v'); await h.page.waitForTimeout(800)
    return { p0, selected, dblDialog, afterDrag, afterCutPaste: await obj(), labelFrom: label.from }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C13-01', '可编辑', '双击行内公式打开公式编辑器，在“LaTeX 源码”中把 mc² 改为 mv² 后确定，公式更新。')
  G('C13-02', '可编辑', '双击显示公式在公式编辑器中把 c² 改为 d²，再选中制表位后的编号“(1)”改为“(3)”，均生效。')
  G('C13-03', '可编辑', '双击分式公式把分子 x+1 改为 x+2，双击根式公式把 √(x+y) 改为三次根式，均生效。')
  G('C13-04', '部分', '矩阵可在公式编辑器中把元素 0 改为 5，但双击分段函数提示“该公式不兼容当前编辑方案”，无法给分段函数加一行。')
  G('C13-05', '可编辑', '双击积分公式在公式编辑器中把上下限 0、1 改为 -1、2 后确定，公式更新。')
  G('C13-06', '部分', '旧式公式对象可单击选中，但双击无编辑入口、拖动不能移动，只能用剪切粘贴把它移到段首。')
}
// ---- C14 中文特殊排版 ----
{
  const P = PROBES
  const after = async (h, id) => (await h.find(id + ' ')).from
  /** from 之后第 n 个指定类型节点的位置（不含故事区，只读）。 */
  const nodePos = (h, type, from, n = 0) => h.ev(([type, from, n]) => { const d = window.classicEditor.editorValue.state.pm.doc; const o = []; d.nodesBetween(from, d.content.size, (x, p) => { if (x.type.name === 'wordStoryStore') return false; if (x.type.name === type) o.push(p) }); return o[n] }, [type, from, n])
  /** 位置处文字的东亚版式保留信息（只读）。 */
  const eaLayout = (h, pos) => h.ev(p => { const n = window.classicEditor.editorValue.state.pm.doc.nodeAt(p); const a = n?.marks.find(m => m.type.name === 'textStyle')?.attrs; return [n?.text, JSON.stringify(a?.litAstTextStylePreservation?.attributes?.eastAsianLayout ?? null)] }, pos)
  /** 双击位置处的原子并记录弹出的对话框。 */
  const dblAtom = async (h, pos) => {
    await h.esc(); await h.reveal(pos, 420)
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    await h.page.mouse.dblclick((c.left + c2.left) / 2 + 1, c.bottom - 6); await h.page.waitForTimeout(700)
    const dialogs = (await h.page.locator('[role=dialog]:visible').allInnerTexts()).map(t => t.replace(/\s+/g, ' ').slice(0, 160))
    await h.esc()
    return { width: c2.left - c.left, dialogs }
  }
  /** 拼音指南对话框文字与输入框（只读快照）。 */
  const rubyDialog = async h => {
    await h.tab('开始'); await h.btn('拼音指南').click(); await h.page.waitForTimeout(600)
    const dlg = h.page.locator('[role=dialog]:visible').last()
    return { dlg, text: (await dlg.innerText()).replace(/\s+/g, ' ').slice(0, 160), inputs: await dlg.locator('input').count() }
  }
  P['C14-01'] = { run: async h => {
    const a = await after(h, 'C14-01')
    // 拼音是独立节点，按注音定位“长大”两个拼音节点。
    const from = await h.ev(a => { let o = null; window.classicEditor.editorValue.state.pm.doc.nodesBetween(a, a + 400, (n, p) => { if (o === null && n.type.name === 'wordRuby' && n.attrs.annotation === 'zhǎng') o = p }); return o }, a)
    const to = await h.ev(f => { const d = window.classicEditor.editorValue.state.pm.doc; return f + d.nodeAt(f).nodeSize + d.nodeAt(f + d.nodeAt(f).nodeSize).nodeSize }, from)
    const r = { from, to }
    // 完整选中已导入的拼音后打开“拼音指南”。
    await h.esc(); await h.reveal(r.from, 400)
    const c1 = await h.coords(r.from), c2 = await h.coords(r.to)
    await h.page.mouse.move(c1.left - 1, c1.bottom - 4); await h.page.mouse.down(); await h.page.mouse.move(c2.left + 1, c2.bottom - 4, { steps: 6 }); await h.page.mouse.up(); await h.page.waitForTimeout(300)
    const existing = await rubyDialog(h)
    await existing.dlg.getByRole('button', { name: '取消' }).click(); await h.page.waitForTimeout(300)
    // 绕行：把已有拼音替换成普通文字，再重新加拼音并改拼音与字号。
    await h.page.keyboard.insertText('长大'); await h.page.waitForTimeout(400)
    const t = await h.find('长大', 0, a); await h.esc(); await h.select(t.from, t.to)
    const fresh = await rubyDialog(h)
    await fresh.dlg.locator('input[aria-label^="长"]').fill('cháng')
    await fresh.dlg.locator('input[aria-label="拼音字号（磅）"]').fill('8')
    await fresh.dlg.getByRole('button', { name: '应用' }).click(); await h.page.waitForTimeout(700)
    const rubies = await h.ev(([f, t]) => { const o = []; window.classicEditor.editorValue.state.pm.doc.nodesBetween(f, t, n => { if (n.type.name === 'wordRuby') o.push(n.textContent + ':' + n.attrs.annotation + ':' + (n.attrs.fontSize ?? n.attrs.annotationMarks?.[0]?.attrs?.fontSize ?? null)) }); return o }, [t.from - 2, t.to + 12])
    return { existing: existing.text, existingInputs: existing.inputs, freshInputs: fresh.inputs, rubies }
  } }
  P['C14-02'] = { run: async h => {
    const a = await after(h, 'C14-02')
    const p = await nodePos(h, 'wordField', a)
    const field = await h.ev(p => window.classicEditor.editorValue.state.pm.doc.nodeAt(p).attrs.instruction, p)
    return { field, ...(await dblAtom(h, p)) }
  } }
  P['C14-03'] = { run: async h => {
    const a = await after(h, 'C14-03')
    const r = await h.find('12', 0, a)
    const before = await eaLayout(h, r.from)
    await h.esc(); await h.select(r.from, r.to); await h.page.keyboard.insertText('11'); await h.page.waitForTimeout(400)
    return { before, after: await eaLayout(h, r.from) }
  } }
  P['C14-04'] = { run: async h => {
    const a = await after(h, 'C14-04')
    const r = await h.find('双行合一示例', 0, a)
    const before = await eaLayout(h, r.from)
    await h.esc(); await h.select(r.from, r.to); await h.page.keyboard.insertText('双行合一改写'); await h.page.waitForTimeout(400)
    return { before, after: await eaLayout(h, r.from) }
  } }
  P['C14-05'] = { run: async h => {
    const a = await after(h, 'C14-05')
    const p = await nodePos(h, 'wordField', a)
    const field = await h.ev(p => window.classicEditor.editorValue.state.pm.doc.nodeAt(p).attrs.instruction, p)
    return { field, ...(await dblAtom(h, p)) }
  } }
  P['C14-06'] = { run: async h => {
    const a = await after(h, 'C14-06')
    const p = await nodePos(h, 'wordFloatingObjectAnchor', a)
    const story = () => h.ev(() => { let o = null; window.classicEditor.editorValue.state.pm.doc.descendants(n => { if (!o && n.type.name === 'wordStory' && /文本框中的文字竖排/.test(n.textContent)) o = n.textContent }); return o })
    const t0 = await story()
    // 文本框位于锚点上方，单击框内空白处选中对象。
    await h.esc(); await h.reveal(p, 700)
    const c = await h.coords(p)
    await h.page.mouse.click(c.left + 90, c.top - 80); await h.page.waitForTimeout(600)
    const selected = await h.sel()
    const tools = await h.page.locator('.qk-classic-editor button:visible').evaluateAll(b => b.map(x => x.getAttribute('aria-label')).filter(l => /文字|方向|环绕|删除对象/.test(l || '')))
    await h.btn('编辑文字').click(); await h.page.waitForTimeout(500)
    await h.page.keyboard.press('End'); await h.page.keyboard.insertText('新增竖排文字'); await h.page.waitForTimeout(500)
    await h.esc()
    return { selected, tools, t0, t1: await story() }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C14-01', '部分', '完整选中导入的拼音后“开始 → 拼音指南”只提示复杂导入注音暂不支持编辑，只能把“长大”重打成普通文字再加拼音，改为 cháng、字号 8 磅。')
  G('C14-02', '不可用', '带圈字符（EQ 域）显示为空白，双击没有任何编辑入口，功能区也没有带圈字符命令。')
  G('C14-03', '不可用', '纵横混排文字可直接改写且保留属性，但纵横混排效果不显示，也没有纵横混排的设置入口。')
  G('C14-04', '不可用', '双行合一文字可直接改写且保留属性，但显示为普通单行文字，没有双行合一及括号的设置入口。')
  G('C14-05', '不可用', '合并字符（EQ 域）显示为空白，双击没有任何编辑入口，功能区也没有合并字符命令。')
  G('C14-06', '不可用', '文本框经“编辑文字”可以输入，但框内文字与整节竖排都按横排显示，对象工具栏也没有文字方向入口。')
}
// ---- C15 控件与对象 ----
{
  const P = PROBES
  const after = async (h, id) => (await h.find(id + ' ')).from
  /** 行内内容控件列表（只读）。 */
  const controls = h => h.ev(() => { const o = []; window.classicEditor.editorValue.state.pm.doc.descendants((n, p) => { if (n.type.name === 'wordInlineContentControl') o.push({ p, type: n.attrs.controlType, text: n.textContent, checked: n.attrs.checkbox?.checked ?? null }) }); return o })
  /** 单击控件内部文字。 */
  const clickIn = async (h, pos) => {
    await h.esc(); await h.reveal(pos, 420)
    const c = await h.coords(pos), c2 = await h.coords(pos + 1)
    await h.page.mouse.click((c.left + c2.left) / 2, c.bottom - 6); await h.page.waitForTimeout(700)
  }
  /** 重复节表格的各行与其重复项标记（只读）。 */
  const repeatRows = h => h.ev(() => { let o = null; window.classicEditor.editorValue.state.pm.doc.descendants((n, p) => { if (!o && n.type.name === 'wordTable' && n.attrs.contentControlRepeatingSections) { o = { p, rows: [] }; n.forEach(r => o.rows.push(r.textContent + '|' + (r.attrs.contentControl?.controlType ?? '-'))) } }); return o })
  /** 位置处域节点摘要（只读）。 */
  const fieldAt = (h, pos) => h.ev(p => { const n = window.classicEditor.editorValue.state.pm.doc.nodeAt(p); return n ? [n.attrs.fieldType, JSON.stringify(n.attrs).match(/"checked":(true|false)/)?.[0] ?? null, n.attrs.cachedValue] : null }, pos)
  P['C15-01'] = { run: async h => {
    await after(h, 'C15-01')
    const c0 = await controls(h)
    const of = t => c0.find(x => x.type === t)
    // 纯文本：在控件内容末尾输入。
    // 控件末尾位置会落到控件外，在最后一个字之前输入。
    const plain = of('text'); await h.esc(); await h.caret(plain.p + plain.text.length)
    await h.page.keyboard.insertText('（已输入）'); await h.page.waitForTimeout(400)
    // 下拉列表：单击控件，在控件面板的下拉框中选“选项三”。
    const dd = (await controls(h)).find(x => x.type === 'dropDownList'); await clickIn(h, dd.p + 1)
    const ddPanel = h.page.locator('[role=dialog]:visible').filter({ hasText: '下拉列表内容控件' })
    await ddPanel.locator('[role=combobox]').first().click(); await h.page.waitForTimeout(300)
    await h.page.locator('[role=option]:visible').filter({ hasText: '选项三' }).click(); await h.page.waitForTimeout(500); await h.esc()
    // 日期：单击控件查看日期面板。
    const date = (await controls(h)).find(x => x.type === 'date'); await clickIn(h, date.p + 2)
    const datePanel = (await h.page.locator('[role=dialog]:visible').allInnerTexts()).join(' ').replace(/\s+/g, ' ').slice(0, 160); await h.esc()
    // 复选框：单击未选中的复选框。
    const box = (await controls(h)).filter(x => x.type === 'checkbox').find(x => !x.checked); await clickIn(h, box.p + 1); await h.esc()
    return { c0, c1: await controls(h), datePanel }
  } }
  P['C15-02'] = { run: async h => {
    await after(h, 'C15-02')
    const t0 = await repeatRows(h)
    const last = await h.find('成员三', 0, t0.p)
    await h.esc(); await h.reveal(last.from, 450)
    const c = await h.coords(last.from + 1)
    // 右键 → 选择范围 → 选择行，再看“更多表格操作”中有无新增重复项入口。
    await h.page.mouse.click(c.left, c.bottom - 6, { button: 'right' }); await h.page.waitForTimeout(500)
    await h.page.locator('[role=menu]:visible').getByText('选择范围', { exact: true }).hover(); await h.page.waitForTimeout(400)
    await h.page.locator('[role=menu]:visible').getByText('选择行', { exact: true }).click(); await h.page.waitForTimeout(600)
    await h.page.locator('button[aria-label="更多表格操作"]:visible').first().click(); await h.page.waitForTimeout(400)
    const more = (await h.page.locator('[role=menu]:visible').last().innerText()).replace(/\s+/g, ' ')
    await h.esc(); await h.esc()
    // 没有新增重复项的入口：用表格行插入按钮在末行后插入一行并填写。
    await h.caret(last.from + 1); await h.page.waitForTimeout(300)
    await h.page.mouse.click(c.left, c.bottom - 6); await h.page.waitForTimeout(500)
    await h.page.locator('button[aria-label^="在第 4 行后插入一行"]').click(); await h.page.waitForTimeout(600)
    await h.page.keyboard.insertText('成员四'); await h.page.waitForTimeout(400)
    return { t0: t0.rows, more, t1: (await repeatRows(h)).rows }
  } }
  P['C15-03'] = { run: async h => {
    const a = await after(h, 'C15-03')
    const pos = await h.ev(a => { const o = {}; window.classicEditor.editorValue.state.pm.doc.nodesBetween(a, a + 400, (n, p) => { if (n.type.name === 'wordField') (o[n.attrs.fieldType] ??= []).push(p) }); return o }, a)
    const cb = pos.FORMCHECKBOX[1], dd = pos.FORMDROPDOWN[0]
    const b0 = await fieldAt(h, cb)
    await clickIn(h, cb)
    const b1 = await fieldAt(h, cb)
    await h.esc(); await h.reveal(cb, 420)
    const c = await h.coords(cb), c2 = await h.coords(cb + 1)
    await h.page.mouse.dblclick((c.left + c2.left) / 2, c.bottom - 6); await h.page.waitForTimeout(700)
    const cbDialog = (await h.page.locator('[role=dialog]:visible').allInnerTexts()).join(' ').replace(/\s+/g, ' ').slice(0, 80)
    await h.page.locator('[role=dialog]:visible').getByRole('button', { name: '关闭' }).click().catch(() => {}); await h.esc()
    await clickIn(h, dd)
    const ddPop = (await h.page.locator('[role=listbox]:visible, [role=menu]:visible, [role=dialog]:visible').allInnerTexts()).join(' ').replace(/\s+/g, ' ').slice(0, 80)
    await h.esc()
    return { b0, b1, cbDialog, ddPop, dd: await fieldAt(h, dd) }
  } }
  P['C15-04'] = { run: async h => {
    const a = await after(h, 'C15-04')
    const obj = () => h.ev(from => { const d = window.classicEditor.editorValue.state.pm.doc; let o = null; d.nodesBetween(from, d.content.size, (n, p) => { if (n.type.name === 'wordStoryStore') return false; if (o === null && n.type.name === 'wordFloatingObjectAnchor') o = p }); return o }, a)
    const p0 = await obj()
    const para = await h.ev(p => { const $ = window.classicEditor.editorValue.state.pm.doc.resolve(p); return [$.start(), $.parent.textContent.slice(0, 30)] }, p0)
    const prev = await h.find('预览图应为四列四行', 0, a)
    await h.esc(); await h.reveal(p0, 300)
    const c = await h.coords(p0), c2 = await h.coords(p0 + 1), ct = await h.coords(prev.from)
    const x = (c.left + c2.left) / 2, y = c.bottom - 20
    await h.page.mouse.click(x, y); await h.page.waitForTimeout(400)
    const selected = await h.sel()
    await h.page.mouse.dblclick(x, y); await h.page.waitForTimeout(600)
    const dblDialog = await h.page.locator('[role=dialog]:visible').count(); await h.esc()
    // 拖到下一段段首。
    await h.page.mouse.click(x, y); await h.page.waitForTimeout(300)
    await h.page.mouse.move(x, y); await h.page.mouse.down(); await h.page.waitForTimeout(150)
    for (let i = 1; i <= 15; i++) { await h.page.mouse.move(x + (ct.left + 1 - x) * i / 15, y + ((ct.top + ct.bottom) / 2 - y) * i / 15); await h.page.waitForTimeout(30) }
    await h.page.mouse.up(); await h.page.waitForTimeout(700)
    const afterDrag = await obj()
    // 拖动无效时用剪切粘贴移到下一段段首。
    let afterCutPaste = afterDrag
    if (afterDrag === p0) {
      await h.page.mouse.click(x, y); await h.page.waitForTimeout(300)
      await h.page.keyboard.press('Meta+x'); await h.page.waitForTimeout(500)
      const target = await h.find('预览图应为四列四行', 0, a)
      await h.caret(target.from); await h.page.keyboard.press('Meta+v'); await h.page.waitForTimeout(800)
      afterCutPaste = await obj()
    }
    const where = await h.ev(p => window.classicEditor.editorValue.state.pm.doc.resolve(p).parent.textContent.slice(0, 20), afterCutPaste)
    return { p0, para, selected, dblDialog, afterDrag, afterCutPaste, where }
  } }
  P['C15-05'] = { run: async h => {
    const a = await after(h, 'C15-05')
    const r = await h.find('岁在癸丑。', 0, a)
    const font = p => h.ev(p => { const n = window.classicEditor.editorValue.state.pm.doc.nodeAt(p); const s = n?.marks.find(m => m.type.name === 'textStyle')?.attrs; return [n?.text?.slice(0, 20), s?.fontFamilyEastAsia ?? s?.fontFamily ?? null, s?.fontSize ?? null] }, p)
    const f0 = await font(r.from)
    await h.esc(); await h.caret(r.to - 1); await h.page.keyboard.insertText('暮春之初'); await h.page.waitForTimeout(400)
    const t = await h.find('暮春之初', 0, a)
    return { f0, f1: await font(t.from), text: await h.ev(p => window.classicEditor.editorValue.state.pm.doc.resolve(p).parent.textContent, t.from) }
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C15-01', '部分', '纯文本控件可输入、单击下拉列表控件在控件面板中选到“选项三”、单击复选框可勾选，但日期控件面板提示导入日期配置暂不可修改，无法选择日期。')
  G('C15-02', '部分', '没有新增重复项的“+”入口，“更多表格操作”只有“行内容控件属性”，只能用表格“在第 4 行后插入一行”新增普通行，新行不属于重复节。')
  G('C15-03', '仅保留', '旧式复选框与下拉窗体域单击没有反应，双击只弹出只读“域信息”（此域暂不支持编辑），无法勾选或选择下拉项。')
  G('C15-04', '部分', '嵌入 Excel 预览可单击选中，但双击无编辑入口、拖动不能移动，只能剪切后粘贴到下一段段首。')
  G('C15-05', '可编辑', '在思源宋体示例文字中输入“暮春之初”，新字沿用原字体与字号（样例未实际嵌入字体文件）。')
}
// ---- C16 国际化 ----
{
  const P = PROBES
  const after = async (h, id) => (await h.find(id + ' ')).from
  /** 位置所在段落的文字与方向（只读）。 */
  const paraAt = (h, pos) => h.ev(p => { const n = window.classicEditor.editorValue.state.pm.doc.resolve(p).parent; return { text: n.textContent, dir: n.attrs.wordParagraph?.direction ?? null } }, pos)
  /** from 之后首个包含 pattern 的段落内部起点（只读）。 */
  const paraStart = (h, from, pattern) => h.ev(([from, pattern]) => { const d = window.classicEditor.editorValue.state.pm.doc; let o = null; d.nodesBetween(from, d.content.size, (n, p) => { if (o === null && n.type.name === 'paragraph' && new RegExp(pattern).test(n.textContent)) o = p + 1 }); return o }, [from, pattern])
  P['C16-01'] = { run: async h => {
    const a = await after(h, 'C16-01')
    const p = await paraStart(h, a, '^مرحبا')
    const before = await paraAt(h, p)
    // 在“مرحبا”之后输入阿拉伯文。
    await h.esc(); await h.reveal(p, 400); await h.caret(p + 5)
    await h.page.keyboard.insertText(' جديد'); await h.page.waitForTimeout(400)
    const typed = await paraAt(h, p)
    // 格式设置 → 段落 → 文字方向“从左到右”。
    const body = await h.inspector('段落')
    await body.getByText('从左到右', { exact: true }).click(); await h.page.waitForTimeout(600)
    await h.closeInspector()
    return { before, typed, after: await paraAt(h, p) }
  } }
  P['C16-02'] = { run: async h => {
    const a = await after(h, 'C16-02')
    const p = await paraStart(h, a, '^同一段落混排')
    const before = await paraAt(h, p)
    const end = p + before.text.length
    await h.esc(); await h.reveal(p, 400); await h.caret(end - 1)
    await h.page.keyboard.insertText('新增中文、日本語、한국어、عربي'); await h.page.waitForTimeout(400)
    return { before: before.text, after: (await paraAt(h, p)).text }
  } }
  P['C16-03'] = { run: async h => {
    const a = await after(h, 'C16-03')
    const out = {}
    for (const [key, pattern, word, insert] of [['hindi', '^नमस्ते', 'नमस्ते', ' नया'], ['thai', '^สวัสดี', 'สวัสดี', 'ใหม่']]) {
      const p = await paraStart(h, a, pattern)
      const before = (await paraAt(h, p)).text
      await h.esc(); await h.reveal(p, 400); await h.caret(p + word.length)
      await h.page.keyboard.insertText(insert); await h.page.waitForTimeout(300)
      const typed = (await paraAt(h, p)).text
      // 删除刚输入的最后一个字。
      await h.page.keyboard.press('Backspace'); await h.page.waitForTimeout(400)
      out[key] = { before: before.slice(0, 24), typed: typed.slice(0, 24), deleted: (await paraAt(h, p)).text.slice(0, 24) }
    }
    return out
  } }
  // 等级与说明（人工观察后定）。
  const G = (id, grade, note) => Object.assign(PROBES[id], { grade, note })
  G('C16-01', '可编辑', '在阿拉伯文段落中输入“جديد”，再经“格式设置 → 段落 → 文字方向”改为从左到右，段落随之左对齐排列。')
  G('C16-02', '可编辑', '在混排段落中输入中文、日文、韩文与阿拉伯文，文字按序插入且显示正常。')
  G('C16-03', '可编辑', '在印地语与泰语段落中输入新词后按退格删除一个字（整个字形簇），结果正确。')
}
// PROBES-END

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [repoArg, date = '2026-12-05', ...cats] = process.argv.slice(2)
  const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
  const docs = join(BENCH, 'documents/probes/docx')
  const { readdir } = await import('node:fs/promises')
  const files = (await readdir(docs)).filter(f => f.endsWith('.docx') && f < 'C17' && (!cats.length || cats.includes(f.slice(0, 3))))
  const browser = await chromium.launch({ headless: true })
  try {
    for (const f of files.sort()) {
      const context = await browser.newContext({ viewport: { width: 2400, height: 1300 }, locale: 'zh-CN', acceptDownloads: true })
      try {
        const page = await context.newPage()
        await page.goto(process.env.CLASSIC_URL || 'http://127.0.0.1:5173/', { waitUntil: 'domcontentloaded', timeout: 60000 })
        await page.locator('.qk-classic-editor').waitFor({ timeout: 60000 })
        const h = makeHelpers(page)
        const r = await runFile(h, join(docs, f), join(BENCH, 'results', date, 'classic', basename(f, '.docx'), 'edit'))
        console.log(JSON.stringify({ file: f, export: r.export, errors: Object.entries(r.probes).filter(([, v]) => v.error).map(([k]) => k) }))
      } finally {
        await context.close()
      }
    }
  } finally {
    await browser.close()
  }
  console.log('csv rows', await writeCsv(join(BENCH, 'results', date, 'edit', 'classic.csv')))
}
