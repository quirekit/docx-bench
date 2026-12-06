// MR Note（mroffice.ai）编辑维度测试脚本：37 个常用（weight 3）探针。
//
// 用法：node tools/edit/mroffice.mjs [C07 C08 ...] [C07-01 ...]
//   不带参数时依次处理全部探针文件；参数可以是文件前缀（C07）或单个探针（C07-01，只做该探针、不导出）。
//
// 流程（与 tools/edit/PROTOCOL.zh-CN.md 一致）：
// 1. 用 quirekit 依赖里的 @playwright/test 启动无界面 Chromium，只读加载 .profiles/mroffice.state.json 登录态；
//    出现“免费注册”即判定为游客模式并立即退出，不尝试登录。
// 2. 每个探针文件经首页“打开文件”卡片上传（产品会把上传件存入账号文件库），等待正文出现。
// 3. 每个探针先滚到自己的标题所在页，截 <探针>-before.png，再只用功能区、右键菜单、对话框、鼠标拖动与键盘完成
//    catalog.yaml 里的 op，截 <探针>-after.png。页面脚本只用于定位元素和读取状态，不修改文档，不用 AI 助手。
// 4. 一个文件的操作全部做完后，用功能区“导出 → Word 文档”导出 export-ops.docx；页面有未写入文件的改动时，
//    产品会询问导出哪一份，脚本选择“按页面写一份副本”。
// 5. 截图与导出写到 results/2026-12-05/mroffice/<文件>/edit/，每文件的操作记录写到临时目录 log-<文件>.json。
//
// 注意：工作区标签页在同一账号的所有会话间同步，打开文档时会关掉之前的评测标签页，因此不能并行运行两个实例。
import { mkdir, writeFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import { existsSync } from 'node:fs'

const ROOT = fileURLToPath(new URL('../../', import.meta.url))
const RESULTS = ROOT + 'results/2026-12-05/mroffice/'
/** Per-file probe operations, filled below. */
const FILES = []

import { createRequire } from 'node:module'
import { pathToFileURL } from 'node:url'
import { execFile } from 'node:child_process'
import { promisify } from 'node:util'
const { chromium } = createRequire(process.env.PLAYWRIGHT_HOST ? process.env.PLAYWRIGHT_HOST + '/package.json' : import.meta.url)('@playwright/test')
const exec = promisify(execFile)
const OUT = process.env.MROFFICE_SCRATCH || ROOT + '.work/mroffice/'
const DOCX = ROOT + 'documents/probes/docx/'
const STATE = ROOT + '.profiles/mroffice.state.json'
const SHEET = 'article.page-sheet >> visible=true'
/** Probe whose blocks text searches are limited to. */
const scope = { id: '' }

/**
 * Launch a browser with the saved sign-in and stop if the workspace is in guest mode.
 * @returns {Promise<{browser: any, page: any}>} Browser and home page.
 */
async function launch() {
  const browser = await chromium.launch({ headless: true })
  const context = await browser.newContext({ storageState: STATE, viewport: { width: 1600, height: 1000 }, locale: 'zh-CN', acceptDownloads: true })
  await context.addInitScript(() => { delete window.showSaveFilePicker })
  const page = await context.newPage()
  page.setDefaultTimeout(15000)
  await page.goto('https://mroffice.ai/', { waitUntil: 'domcontentloaded', timeout: 90000 })
  await page.waitForTimeout(8000)
  if (await page.getByText('免费注册').filter({ visible: true }).count()) { await browser.close(); throw new Error('GUEST MODE') }
  return { browser, page }
}

/**
 * First characters of the DOCX body.
 * @param {string} file DOCX path.
 * @returns {Promise<string>} Up to 10 characters.
 */
async function firstText(file) {
  const { stdout } = await exec('unzip', ['-p', file, 'word/document.xml'], { maxBuffer: 256 << 20 })
  return [...stdout.matchAll(/<w:t(?:\s[^>]*)?>([^<]*)</g)].map(m => m[1]).join('').replace(/\s+/g, '').slice(0, 10)
}

/**
 * Open a DOCX through the home page's 打开文件 card and wait until it is shown.
 * @param {any} page Home page.
 * @param {string} file DOCX path.
 * @returns {Promise<void>}
 */
async function openDoc(page, file) {
  // Close restored benchmark tabs so only this document's sheets are visible.
  for (let n = 0; n < 30; n++) {
    const close = page.getByRole('button', { name: /^关闭「(C\d{2}-|GW\d{2}|PA\d{2})/ })
    if (!await close.count()) break
    await close.last().click({ timeout: 5000 }).catch(() => {})
    await page.waitForTimeout(300)
  }
  await page.getByRole('button', { name: '拒绝非必要' }).click({ timeout: 2000 }).catch(() => {})
  const expected = await firstText(file)
  await page.getByText('首页', { exact: true }).filter({ visible: true }).first().click()
  const [chooser] = await Promise.all([page.waitForEvent('filechooser', { timeout: 30000 }), page.getByText('打开文件', { exact: true }).filter({ visible: true }).first().click()])
  await chooser.setFiles(file)
  const deadline = Date.now() + 180000
  while (Date.now() < deadline) {
    await page.waitForTimeout(2000)
    const ok = await page.evaluate(e => [...document.querySelectorAll('.ProseMirror')].filter(x => x.offsetParent).some(x => x.innerText.replace(/\s+/g, '').startsWith(e)), expected)
    if (ok) { await page.waitForTimeout(4000); return }
  }
  throw new Error('document not shown')
}

/**
 * Scroll the visible editor so that the given text is in view, and return its client rect.
 * @param {any} page Editor page.
 * @param {string} text Text to find in the visible editor.
 * @param {number} [nth] Which occurrence.
 * @returns {Promise<{x:number,y:number,width:number,height:number}|null>} Rect of the text range.
 */
async function findText(page, text, nth = 0) {
  return page.evaluate(([text, nth]) => {
    const editor = [...document.querySelectorAll('.ProseMirror')].find(e => e.offsetParent)
    const walker = document.createTreeWalker(editor, NodeFilter.SHOW_TEXT)
    let n = 0
    for (let node; (node = walker.nextNode());) {
      const i = node.data.indexOf(text)
      if (i < 0) continue
      if (n++ < nth) continue
      node.parentElement.scrollIntoView({ block: 'center' })
      const r = document.createRange(); r.setStart(node, i); r.setEnd(node, i + text.length)
      const b = r.getBoundingClientRect()
      return { x: b.left, y: b.top, width: b.width, height: b.height }
    }
    return null
  }, [text, nth])
}

/**
 * Select text by dragging the mouse from its start to its end, like a user.
 * @param {any} page Editor page.
 * @param {string} text Text to select.
 * @param {number} [nth] Occurrence.
 * @param {number} [offset] Start offset inside the text.
 * @param {number} [length] Length to select.
 * @returns {Promise<boolean>} Whether the exact text got selected.
 */
async function selectText(page, text, nth = 0, offset = 0, length = text.length) {
  for (let attempt = 0; attempt < 5; attempt++) {
    const r = await page.evaluate(([text, nth, offset, length, scope]) => {
      const editor = [...document.querySelectorAll('.ProseMirror')].find(e => e.offsetParent)
      // Search block by block so text split across formatting spans is still found.
      let n = 0
      const blocks = [...editor.querySelectorAll('p,h1,h2,h3,h4,h5,h6')].filter(b => !b.querySelector('p'))
      const start = scope ? blocks.findIndex(b => b.textContent.trim().startsWith(scope + ' ')) : 0
      if (start < 0) return null
      let end = blocks.findIndex((b, k) => k > start && /^C\d\d-\d\d\s/.test(b.textContent.trim()))
      for (const block of blocks.slice(start, end < 0 ? undefined : end)) {
        const nodes = []; const w = document.createTreeWalker(block, NodeFilter.SHOW_TEXT)
        for (let x; (x = w.nextNode());) if (!x.parentElement.closest('.mrnote-formatting-mark')) nodes.push(x)
        const all = nodes.map(x => x.data).join('')
        let i = -1, from = 0
        while ((i = all.indexOf(text, from)) >= 0 && n++ < nth) from = i + 1
        if (i < 0) continue
        const at = k => { for (const x of nodes) { if (k <= x.data.length) return [x, k]; k -= x.data.length } }
        const range = document.createRange(); range.setStart(...at(i + offset)); range.setEnd(...at(i + offset + length))
        const b = range.getBoundingClientRect()
        if (b.top < 210 || b.bottom > innerHeight - 60) { block.scrollIntoView({ block: 'center' }); return 'scrolled' }
        const rects = [...range.getClientRects()].filter(q => q.width > 0)
        const a = rects[0], z = rects[rects.length - 1]
        return { x1: a.left, y1: a.top + a.height / 2, x2: z.right, y2: z.top + z.height / 2 }
      }
      return null
    }, [text, nth, offset, length, scope.id])
    if (!r) return false
    if (r === 'scrolled') { await page.waitForTimeout(1200); continue }
    await page.mouse.move(r.x1 + 0.3, r.y1)
    await page.mouse.down()
    await page.mouse.move((r.x1 + r.x2) / 2, (r.y1 + r.y2) / 2, { steps: 4 })
    await page.mouse.move(r.x2 - 0.3, r.y2, { steps: 4 })
    await page.mouse.up()
    await page.waitForTimeout(500)
    const got = (await page.evaluate(() => getSelection().toString())).replace(/\s+/g, '')
    if (got === text.slice(offset, offset + length).replace(/\s+/g, '')) return true
    await page.waitForTimeout(800)
  }
  return false
}

/**
 * Put the caret in a text: click at the given character offset of the matched text.
 * @param {any} page Editor page.
 * @param {string} text Text to find.
 * @param {number} [offset] Caret offset inside the text (0 = before first char).
 * @param {number} [nth] Occurrence.
 * @returns {Promise<boolean>} Whether clicked.
 */
async function clickText(page, text, offset = 0, nth = 0) {
  for (let attempt = 0; attempt < 4; attempt++) {
    const r = await page.evaluate(([text, nth, offset, scope]) => {
      const editor = [...document.querySelectorAll('.ProseMirror')].find(e => e.offsetParent)
      let n = 0
      const blocks = [...editor.querySelectorAll('p,h1,h2,h3,h4,h5,h6')].filter(b => !b.querySelector('p'))
      const start = scope ? blocks.findIndex(b => b.textContent.trim().startsWith(scope + ' ')) : 0
      if (start < 0) return null
      let end = blocks.findIndex((b, k) => k > start && /^C\d\d-\d\d\s/.test(b.textContent.trim()))
      for (const block of blocks.slice(start, end < 0 ? undefined : end)) {
        const nodes = []; const w = document.createTreeWalker(block, NodeFilter.SHOW_TEXT)
        for (let x; (x = w.nextNode());) if (!x.parentElement.closest('.mrnote-formatting-mark')) nodes.push(x)
        const all = nodes.map(x => x.data).join('')
        let i = -1, from = 0
        while ((i = all.indexOf(text, from)) >= 0 && n++ < nth) from = i + 1
        if (i < 0) continue
        let k = i + offset, node
        for (const x of nodes) { if (k < x.data.length || x === nodes[nodes.length - 1]) { node = x; break } k -= x.data.length }
        const range = document.createRange()
        const atEnd = k >= node.data.length
        if (atEnd) { range.setStart(node, node.data.length - 1); range.setEnd(node, node.data.length) } else { range.setStart(node, k); range.setEnd(node, k + 1) }
        const b = range.getBoundingClientRect()
        if (b.top < 210 || b.bottom > innerHeight - 60) { block.scrollIntoView({ block: 'center' }); return 'scrolled' }
        return { x: atEnd ? b.right - 0.5 : b.left + 0.5, y: b.top + b.height / 2 }
      }
      return null
    }, [text, nth, offset, scope.id])
    if (!r) return false
    if (r === 'scrolled') { await page.waitForTimeout(1200); continue }
    await page.mouse.click(r.x, r.y)
    await page.waitForTimeout(400)
    return true
  }
  return false
}

/**
 * Click a visible control by its accessible name.
 * @param {any} page Page.
 * @param {string|RegExp} name Accessible name.
 * @returns {Promise<void>}
 */
async function btn(page, name) {
  await page.getByRole('button', { name, exact: typeof name === 'string' }).filter({ visible: true }).first().click({ timeout: 8000 })
  await page.waitForTimeout(500)
}

/**
 * Bring the page containing a probe heading to the top of the view.
 * @param {any} page Editor page.
 * @param {string} id Probe id such as C01-03.
 * @returns {Promise<boolean>} Whether the heading was found.
 */
async function gotoProbe(page, id) {
  scope.id = id
  let blank = 0
  for (let step = 0; step < 80; step++) {
    const where = await page.evaluate(id => {
      const editor = [...document.querySelectorAll('.ProseMirror')].find(e => e.offsetParent)
      const heads = [...editor.querySelectorAll('p,h1,h2,h3,h4')].map(e => e.textContent.trim()).filter(t => /^C\d\d-\d\d\s/.test(t)).map(t => t.slice(0, 6))
      const p = [...editor.querySelectorAll('p,h1,h2,h3,h4')].find(e => e.textContent.trim().startsWith(id + ' '))
      if (p) {
        const b = p.getBoundingClientRect()
        if (b.top > 200 && b.top < 420) return 'here'
        // Scroll the document window so the heading sits just below the ribbon.
        let sc = p.parentElement
        while (sc && !(/(auto|scroll)/.test(getComputedStyle(sc).overflowY) && sc.scrollHeight > sc.clientHeight)) sc = sc.parentElement
        if (!sc) { p.scrollIntoView({ block: 'start' }); return 'jump' }
        // At the end of the document the heading cannot reach the ribbon line; any visible spot will do.
        if (b.top > 200 && b.top < 800 && sc.scrollTop + sc.clientHeight >= sc.scrollHeight - 2) return 'here'
        sc.scrollBy(0, Math.round(b.top - 300))
        return 'moved'
      }
      if (!heads.length) return 'none'
      return heads[heads.length - 1] < id ? 'down' : 'up'
    }, id)
    if (where === 'here') return true
    if (where === 'moved') { await page.waitForTimeout(700); continue }
    if (where === 'jump') { await page.waitForTimeout(1000); await page.mouse.move(800, 600); await page.mouse.wheel(0, -90); await page.waitForTimeout(800); continue }
    // Pages without a probe heading: scroll down first, then turn back up once the end is passed.
    blank = where === 'none' ? blank + 1 : 0
    const down = where === 'down' || (where === 'none' && blank <= 8)
    await page.mouse.move(800, 600)
    await page.mouse.wheel(0, down ? 900 : -900)
    await page.waitForTimeout(500)
  }
  return false
}

/**
 * Describe form controls inside the visible dialog.
 * @param {any} page Page.
 * @returns {Promise<string>} One line per control.
 */
const dialogControls = page => page.evaluate(() => {
  const ok = [...document.querySelectorAll('button')].filter(e => e.offsetParent && /^(确定|取消|关闭)$/.test(e.innerText.trim())).pop()
  let d = ok; while (d && d.parentElement && d.getBoundingClientRect().height < 150) d = d.parentElement
  if (!d) return 'no dialog'
  return [...d.querySelectorAll('input,select,button,[role=combobox],[role=tab],[role=checkbox],[role=radio]')].filter(e => e.getBoundingClientRect().width > 0).map(e => {
    const b = e.getBoundingClientRect()
    return [e.tagName, e.type || e.getAttribute('role') || '', e.getAttribute('aria-label') || e.id || '', (e.innerText || e.value || '').trim().slice(0, 30), e.tagName === 'SELECT' ? [...e.options].map(o => o.text).join('|').slice(0, 200) : '', Math.round(b.left), Math.round(b.top)].join(' ; ')
  }).join('\n')
})

/**
 * Text of the current DOM selection.
 * @param {any} page Editor page.
 * @returns {Promise<string>} Selected text.
 */
const selected = page => page.evaluate(() => getSelection().toString())

/**
 * Export the open document as Word.
 * @param {any} page Editor page.
 * @param {string} target Output path.
 * @returns {Promise<void>}
 */
async function exportWord(page, target) {
  await page.keyboard.press('Escape')
  // Export works on the saved server copy, so wait for the save indicator first.
  await page.getByText('已保存', { exact: true }).filter({ visible: true }).first().waitFor({ timeout: 90000 }).catch(() => {})
  await page.getByRole('button', { name: '导出', exact: true }).first().click()
  const item = page.getByText(/^Word 文档( · 保留修订记录)?$/).filter({ visible: true }).first()
  await page.waitForTimeout(800)
  await page.screenshot({ path: OUT + 'export-menu.png' })
  const download = page.waitForEvent('download', { timeout: 240000 })
  await item.click()
  // When some edits cannot be written into the saved file, the product asks which copy to export; take the copy rewritten from the page.
  const copy = page.getByRole('button', { name: /^(按页面写一份副本|仍然导出最终副本)$/ }).filter({ visible: true })
  await copy.waitFor({ timeout: 30000 }).then(async () => { await page.screenshot({ path: OUT + 'export-confirm.png' }); exportWord.confirmed = true; await copy.click() }).catch(() => {})
  setTimeout(() => page.screenshot({ path: OUT + 'export-wait.png' }).catch(() => {}), 20000)
  const file = await download
  await file.saveAs(target)
}

/**
 * Visible button and menu labels, for finding UI entries.
 * @param {any} page Page.
 * @returns {Promise<string[]>} Labels.
 */
const labels = page => page.evaluate(() => [...document.querySelectorAll('button,[role=menuitem],[role=tab],[role=option],select,input,label')]
  .filter(e => e.offsetParent && e.getBoundingClientRect().width > 0)
  .map(e => (e.getAttribute('aria-label') || e.getAttribute('title') || e.innerText || e.value || e.tagName).trim().replace(/\s+/g, ' ').slice(0, 40)))

/**
 * Locate the form control under a label in the visible dialog: the nearest input or select below the label text.
 * @param {any} page Page.
 * @param {string} label Exact label text.
 * @returns {Promise<any>} Playwright locator of the control.
 */
async function field(page, label) {
  const hit = await page.evaluate(label => {
    const dialogs = [...document.querySelectorAll('[role=dialog]')].filter(e => e.getBoundingClientRect().width > 0)
    const d = dialogs[dialogs.length - 1]
    const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden' }
    const lab = [...d.querySelectorAll('*')].find(e => vis(e) && [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim() === label))
    if (!lab) return null
    const lr = lab.getBoundingClientRect()
    let best = null
    for (const tag of ['input', 'select']) {
      const all = [...d.querySelectorAll(tag)].filter(e => vis(e) && e.type !== 'checkbox')
      all.forEach((e, index) => {
        const r = e.getBoundingClientRect(); const dy = r.top - lr.bottom; const dx = Math.abs(r.left - lr.left)
        if (dy < -4 || dy > 40 || dx > 60) return
        const score = dy + dx
        if (!best || score < best.score) best = { tag, index, score }
      })
    }
    return best
  }, label)
  if (!hit) throw new Error('no field for ' + label)
  return page.getByRole('dialog').filter({ visible: true }).last().locator(`${hit.tag}:not([type=checkbox]) >> visible=true`).nth(hit.index)
}

/**
 * Set a checkbox in the visible dialog by its label text.
 * @param {any} page Page.
 * @param {string} label Label text.
 * @param {boolean} on Desired state.
 * @returns {Promise<boolean>} State before the change.
 */
async function check(page, label, on) {
  const d = page.getByRole('dialog').filter({ visible: true }).last()
  const box = d.locator('label', { hasText: label }).filter({ visible: true }).first().locator('input[type=checkbox]')
  const was = await box.isChecked()
  if (was !== on) await d.getByText(label, { exact: true }).filter({ visible: true }).first().click()
  return was
}

/**
 * Click a dialog tab or button by text.
 * @param {any} page Page.
 * @param {string} text Button text.
 * @returns {Promise<void>}
 */
async function dlgBtn(page, text) {
  await page.getByRole('dialog').filter({ visible: true }).last().getByRole('button', { name: text, exact: true }).filter({ visible: true }).first().click()
  await page.waitForTimeout(500)
}

/**
 * Bounding box of the page sheet that holds the given text.
 * @param {any} page Page.
 * @param {string} text Text in the sheet body.
 * @param {number} [nth] Occurrence.
 * @returns {Promise<{x:number,y:number,width:number,height:number}|null>} Sheet box in the viewport.
 */
const sheetOf = (page, text, nth = 0) => page.evaluate(([text, nth]) => {
  const editor = [...document.querySelectorAll('.ProseMirror')].find(e => e.offsetParent)
  const ps = [...editor.querySelectorAll('p,h1,h2,h3,h4')].filter(p => p.textContent.includes(text))
  const p = ps[nth]; if (!p) return null
  const r0 = p.getBoundingClientRect()
  const sheet = [...document.querySelectorAll('article.page-sheet')].filter(s => s.offsetParent).find(s => { const r = s.getBoundingClientRect(); return r.top <= r0.top && r.bottom >= r0.bottom && r.left <= r0.left })
  if (!sheet) return null
  const r = sheet.getBoundingClientRect(); return { x: r.left, y: r.top, width: r.width, height: r.height }
}, [text, nth])

/**
 * Double-click the header or footer band of the sheet holding the text, scrolling it into view first.
 * @param {any} page Page.
 * @param {string} text Body text on that sheet.
 * @param {'header'|'footer'} part Which band.
 * @param {number} [nth] Occurrence of the text.
 * @returns {Promise<boolean>} Whether the sheet was found.
 */
async function editBand(page, text, part, nth = 0) {
  for (let i = 0; i < 6; i++) {
    const s = await sheetOf(page, text, nth)
    if (!s) return false
    const y = part === 'header' ? s.y + 48 : s.y + s.height - 48
    if (y < 220) { await page.mouse.move(800, 600); await page.mouse.wheel(0, y - 400); await page.waitForTimeout(700); continue }
    if (y > 940) { await page.mouse.move(800, 600); await page.mouse.wheel(0, y - 700); await page.waitForTimeout(700); continue }
    await page.mouse.dblclick(s.x + s.width / 2, y); await page.waitForTimeout(1200)
    return true
  }
  return false
}

/** Helpers handed to every probe operation. */
const L = { exec, OUT, DOCX, STATE, SHEET, scope, launch, firstText, openDoc, findText, selectText, clickText, btn, gotoProbe, dialogControls, selected, exportWord, labels, field, check, dlgBtn, sheetOf, editBand }

/** Operations for C01. */
FILES.push((() => {
  // C01 字符格式：常用探针的界面操作。
  const file = 'C01-字符格式.docx'

  /** Run-level formatting of the current selection's first text, read back for checking. */
  const css = page => page.evaluate(() => {
    const s = getSelection(); const n = s.anchorNode; const e = (n && n.nodeType === 3 ? n.parentElement : n)
    const st = getComputedStyle(e)
    return { font: st.fontFamily, size: st.fontSize, deco: st.textDecorationLine + ' ' + st.textDecorationStyle + ' ' + st.textDecorationColor, va: st.verticalAlign, bg: st.backgroundColor, top: st.top, pos: st.position, text: s.toString().slice(0, 20) }
  })
  const dialog = page => page.getByRole('dialog').filter({ visible: true }).last()
  async function fontDialog(page, L) { await L.btn(page, '字体高级设置'); await page.waitForTimeout(700); return dialog(page) }

  const ops = {
    'C01-01': async (page, L) => {
      if (!await L.selectText(page, '永和九年，岁在癸丑。The quick brown fox 0123456789.', 0)) throw new Error('select failed')
      const d = await fontDialog(page, L)
      await d.locator('select').nth(0).selectOption({ label: 'Arial' })
      await d.locator('select').nth(1).selectOption({ label: '黑体' })
      await page.screenshot({ path: L.OUT + 'c0101-dlg.png' })
      await d.getByRole('button', { name: '确定' }).click(); await page.waitForTimeout(800)
      await L.selectText(page, '永和九年，岁在癸丑。', 0); const a = await css(page)
      await L.selectText(page, 'The quick brown fox', 0); const b = await css(page)
      return [a, b]
    },
    'C01-02': async (page, L) => {
      if (!await L.selectText(page, '五号 字号文字 Ag', 0)) throw new Error('select failed')
      const size = page.getByRole('combobox', { name: '字号' }).filter({ visible: true }).first()
      await size.click(); await size.fill('小四'); await size.press('Enter'); await page.waitForTimeout(800)
      await L.selectText(page, '五号 字号文字 Ag', 0); const a = await css(page)
      // The font dialog's size list, to see whether Chinese size names are offered anywhere.
      const d = await fontDialog(page, L)
      await d.getByRole('button', { name: '字号' }).click(); await page.waitForTimeout(500)
      const names = await page.evaluate(() => [...document.querySelectorAll('[role=option],[role=menuitem],[role=menuitemradio]')].filter(e => e.offsetParent).map(e => e.innerText.trim()).join('|'))
      await page.keyboard.press('Escape'); await page.waitForTimeout(300)
      let viaDialog = false
      if (/小四/.test(names)) { await page.getByRole('option', { name: '小四' }).or(page.getByRole('menuitem', { name: '小四' })).filter({ visible: true }).first().click().catch(() => {}) }
      await d.getByRole('button', { name: '取消' }).click().catch(() => {}); await page.waitForTimeout(400)
      if (a.size !== '16px') {
        if (/小四/.test(names)) {
          const d2 = await fontDialog(page, L)
          await d2.getByRole('button', { name: '字号' }).click(); await page.waitForTimeout(400)
          await page.getByRole('option', { name: '小四', exact: true }).or(page.getByRole('menuitem', { name: '小四', exact: true })).or(page.getByRole('menuitemradio', { name: '小四', exact: true })).filter({ visible: true }).first().click()
          await page.waitForTimeout(300)
          await d2.getByRole('button', { name: '确定' }).click(); await page.waitForTimeout(800); viaDialog = true
        } else { await L.selectText(page, '五号 字号文字 Ag', 0); await size.click(); await size.fill('12'); await size.press('Enter'); await page.waitForTimeout(800) }
      }
      await L.selectText(page, '五号 字号文字 Ag', 0); const a2 = await css(page)
      await page.screenshot({ path: L.OUT + 'c0102-mid.png' })
      await size.click(); await size.fill('20'); await size.press('Enter'); await page.waitForTimeout(800)
      await L.selectText(page, '五号 字号文字 Ag', 0); const b = await css(page)
      return { typed小四: a.size, names, viaDialog, after小四: a2.size, after20: b.size }
    },
    'C01-03': async (page, L) => {
      if (!await L.selectText(page, '永和九年，岁在癸丑。The quick brown fox 0123456789.', 0)) throw new Error('select failed')
      await L.btn(page, '下划线样式和颜色')
      await page.getByRole('menuitem', { name: '波浪线' }).or(page.getByText('波浪线', { exact: true })).filter({ visible: true }).first().click(); await page.waitForTimeout(600)
      await L.selectText(page, '永和九年，岁在癸丑。The quick brown fox 0123456789.', 0)
      await L.btn(page, '下划线样式和颜色')
      // The colour dots carry no labels; the third one under 下划线颜色 is red.
      const h = await page.getByText('下划线颜色', { exact: true }).filter({ visible: true }).first().boundingBox()
      await page.mouse.click(h.x + 61, h.y + h.height / 2 + 27); await page.waitForTimeout(600)
      await L.selectText(page, '永和九年，岁在癸丑。The quick brown fox 0123456789.', 0)
      return await css(page)
    },
    'C01-04': async (page, L) => {
      if (!await L.selectText(page, '永和九年，岁在癸丑。The quick brown fox 0123456789.', 0)) throw new Error('select failed')
      let d = await fontDialog(page, L)
      const boxes = d.locator('input[type=checkbox]')
      await d.getByText('双删除线', { exact: true }).click()
      const st1 = [await boxes.nth(0).isChecked(), await boxes.nth(1).isChecked()]
      await d.getByRole('button', { name: '确定' }).click(); await page.waitForTimeout(800)
      await L.selectText(page, '永和九年，岁在癸丑。The quick brown fox 0123456789.', 1)
      d = await fontDialog(page, L)
      const before2 = [await boxes.nth(0).isChecked(), await boxes.nth(1).isChecked()]
      if (await d.locator('input[type=checkbox]').nth(1).isChecked()) await d.getByText('双删除线', { exact: true }).click()
      if (await d.locator('input[type=checkbox]').nth(0).isChecked()) await d.getByText('删除线', { exact: true }).click()
      await d.getByRole('button', { name: '确定' }).click(); await page.waitForTimeout(800)
      await L.selectText(page, '永和九年，岁在癸丑。The quick brown fox 0123456789.', 0); const a = await css(page)
      await L.selectText(page, '永和九年，岁在癸丑。The quick brown fox 0123456789.', 1); const b = await css(page)
      return { st1, before2, a, b }
    },
    'C01-05': async (page, L) => {
      if (!await L.selectText(page, 'm2', 0, 1, 1)) throw new Error('select m2 failed')
      const a0 = await css(page)
      await L.btn(page, '下标'); await page.waitForTimeout(500)
      await L.selectText(page, 'm2', 0, 1, 1); const a = await css(page)
      if (!await L.selectText(page, '降低。', 0, 0, 2)) throw new Error('select 降低 failed')
      const d = await fontDialog(page, L)
      await d.locator('#document-font-dialog-tab-advanced').click(); await page.waitForTimeout(400)
      await d.locator('select >> visible=true').first().selectOption({ label: '提升' })
      await page.waitForTimeout(300)
      const before = await L.dialogControls(page)
      const pt = d.locator('input:not([type=checkbox]) >> visible=true').nth(3)
      await pt.fill('3'); await pt.press('Tab')
      await page.screenshot({ path: L.OUT + 'c0105-dlg.png' })
      const after = await L.dialogControls(page)
      await d.getByRole('button', { name: '确定' }).click(); await page.waitForTimeout(800)
      return { a0, a, before, after }
    },
    'C01-07': async (page, L) => {
      if (!await L.selectText(page, '永和九年，岁在癸丑。The quick brown fox 0123456789.', 0)) throw new Error('select failed')
      await L.btn(page, '选择高亮颜色')
      // The palette has no pure green; enter Word's bright green (#00FF00) in the custom highlight colour box.
      await page.getByText('自定义高亮颜色').filter({ visible: true }).first().click(); await page.waitForTimeout(600)
      const hex = page.locator('input >> visible=true').filter({ hasNot: page.locator('[aria-label=字号]') }).last()
      await hex.fill('#00FF00'); await hex.press('Enter'); await page.waitForTimeout(600)
      await page.keyboard.press('Escape')
      await L.selectText(page, '永和九年，岁在癸丑。The quick brown fox 0123456789.', 0); const a = await css(page)
      await L.selectText(page, '黄色突出显示：', 0)
      await L.btn(page, '字符底纹'); await page.waitForTimeout(600)
      await L.selectText(page, '黄色突出显示：', 0); const b = await css(page)
      return { a, b }
    },
    'C01-06': async (page, L) => {
      // 字体对话框“高级”页：字符缩放与字符间距（磅，负值为紧缩）是两个数字框。
      const LINE = '永和九年，岁在癸丑。The quick brown fox 0123456789.'
      if (!await L.selectText(page, LINE, 0)) throw new Error('select failed')
      let d = await fontDialog(page, L)
      await d.locator('#document-font-dialog-tab-advanced').click(); await page.waitForTimeout(400)
      const spacing = d.getByLabel('字符间距 (磅)')
      const was = await spacing.inputValue()
      await spacing.fill('-1'); await spacing.press('Tab')
      await page.screenshot({ path: L.OUT + 'c0106-dlg1.png' })
      await d.getByRole('button', { name: '确定' }).click(); await page.waitForTimeout(800)
      if (!await L.selectText(page, '缩放文字 Scale', 0)) throw new Error('select scale failed')
      d = await fontDialog(page, L)
      await d.locator('#document-font-dialog-tab-advanced').click(); await page.waitForTimeout(400)
      const scale = d.locator('input[type=number] >> visible=true').first()
      const was2 = await scale.inputValue()
      await scale.fill('150'); await scale.press('Tab')
      await page.screenshot({ path: L.OUT + 'c0106-dlg2.png' })
      await d.getByRole('button', { name: '确定' }).click(); await page.waitForTimeout(800)
      await L.selectText(page, LINE, 0); const a = await css(page)
      return { was, was2, a }
    },
    'C01-09': async (page, L) => {
      // 字体对话框“字体”页的着重号下拉框。
      if (!await L.selectText(page, '着重号与 Word 一致', 0)) throw new Error('select failed')
      const d = await fontDialog(page, L)
      const mark = d.getByTestId('document-font-dialog-emphasis')
      await mark.selectOption({ index: 1 }, { force: true })
      await page.screenshot({ path: L.OUT + 'c0109-dlg.png' })
      await d.getByRole('button', { name: '确定' }).click(); await page.waitForTimeout(800)
      return await page.evaluate(() => { const e = getSelection().anchorNode?.parentElement; return e ? getComputedStyle(e).textEmphasis || getComputedStyle(e).webkitTextEmphasis : '' })
    },
  }

  return { file, ops }
})())

/** Operations for C02. */
FILES.push((() => {
  // C02 段落：常用探针的界面操作。
  const file = 'C02-段落.docx'
  const SAMPLE = '段落是版面排列的基本单位'
  const INDENT = '排版引擎先按可用宽度'

  /**
   * Open 开始 → 段落… for the paragraph that holds the caret.
   * @param {any} page Page.
   * @param {any} L Helpers.
   * @returns {Promise<void>}
   */
  async function paragraphDialog(page, L) { await L.btn(page, '段落…'); await page.waitForTimeout(700) }

  /**
   * Fill a text field and leave it.
   * @param {any} loc Field.
   * @param {string} value Value.
   * @returns {Promise<void>}
   */
  async function put(loc, value) { await loc.click(); await loc.fill(value); await loc.press('Tab') }

  const ops = {
    'C02-01': async (page, L) => {
      if (!await L.clickText(page, SAMPLE, 3, 1)) throw new Error('no centred paragraph')
      await L.btn(page, '分散对齐'); await page.waitForTimeout(800)
      return 'distributed'
    },
    'C02-02': async (page, L) => {
      if (!await L.clickText(page, INDENT, 3, 1)) throw new Error('no first-line paragraph')
      await paragraphDialog(page, L)
      await (await L.field(page, '特殊格式')).selectOption({ label: '悬挂' })
      await put(await L.field(page, '磅值'), '2')
      await put(await L.field(page, '左缩进'), '2')
      await page.screenshot({ path: L.OUT + 'c0202-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(800)
      return 'hanging 2 chars, left 2 chars'
    },
    'C02-03': async (page, L) => {
      if (!await L.clickText(page, SAMPLE, 3, 1)) throw new Error('no 1.5 paragraph')
      await paragraphDialog(page, L)
      await (await L.field(page, '行距')).selectOption({ label: '固定值' })
      await put(await L.field(page, '设置值'), '20')
      await page.screenshot({ path: L.OUT + 'c0203-dlg1.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(800)
      if (!await L.clickText(page, SAMPLE, 3, 3)) throw new Error('no at-least paragraph')
      await paragraphDialog(page, L)
      await (await L.field(page, '行距')).selectOption({ label: '双倍行距' })
      await page.screenshot({ path: L.OUT + 'c0203-dlg2.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(800)
      return 'exact 20, double'
    },
    'C02-04': async (page, L) => {
      if (!await L.clickText(page, '段前 1 行、段后 0.5 行', 3)) throw new Error('no line-unit paragraph')
      await paragraphDialog(page, L)
      const before = await (await L.field(page, '段前（磅）')).inputValue()
      const after = await (await L.field(page, '段后（磅）')).inputValue()
      await put(await L.field(page, '段前（磅）'), '12')
      await put(await L.field(page, '段后（磅）'), '18')
      await page.screenshot({ path: L.OUT + 'c0204-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(800)
      return { before, after }
    },
    'C02-09': async (page, L) => {
      if (!await L.clickText(page, '他说：', 1)) throw new Error('no compression paragraph')
      await paragraphDialog(page, L)
      await page.locator('#document-paragraph-tab-asian').click(); await page.waitForTimeout(500)
      const was1 = await L.check(page, '允许行首标点压缩', true)
      await page.screenshot({ path: L.OUT + 'c0209-dlg1.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(800)
      if (!await L.clickText(page, '使用Word 2016', 3, 0)) throw new Error('no autospace paragraph')
      await paragraphDialog(page, L)
      await page.locator('#document-paragraph-tab-asian').click(); await page.waitForTimeout(500)
      const was2 = await L.check(page, '自动调整中文与西文之间的间距', false)
      const was3 = await L.check(page, '自动调整中文与数字之间的间距', false)
      await page.screenshot({ path: L.OUT + 'c0209-dlg2.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(800)
      return { was1, was2, was3 }
    },
    'C02-05': async (page, L) => {
      // 段落… → 制表位…：在“金额”段新增 12 厘米小数点对齐、点前导符的制表位，再清除原有的 7.96 厘米制表位。
      if (!await L.clickText(page, '金额', 1)) throw new Error('no paragraph')
      await paragraphDialog(page, L)
      await L.dlgBtn(page, '制表位…'); await page.waitForTimeout(800)
      const d = page.getByRole('dialog').filter({ visible: true }).last()
      const listBefore = await d.innerText()
      await d.locator('#document-tab-stops-position').fill('12')
      await d.locator('input[type=radio][value=decimal]').check()
      await d.locator('input[type=radio][value=dot]').check()
      await L.dlgBtn(page, '设置'); await page.waitForTimeout(500)
      await d.locator('button', { hasText: '7.96 厘米' }).first().click(); await page.waitForTimeout(400)
      await L.dlgBtn(page, '清除'); await page.waitForTimeout(500)
      const listAfter = await d.innerText()
      await page.screenshot({ path: L.OUT + 'c0205-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(800)
      if (await page.getByRole('dialog').filter({ visible: true }).count()) { await L.dlgBtn(page, '确定'); await page.waitForTimeout(800) }
      return { listBefore: listBefore.replace(/\s+/g, ' ').slice(0, 200), listAfter: listAfter.replace(/\s+/g, ' ').slice(0, 200) }
    },
    'C02-06': async (page, L) => {
      // 开始 → 边框/底纹 下拉：样式选双线、颜色选绿色，直接作用于已有边框；段落底纹下拉选黄色。
      if (!await L.clickText(page, '红色边框段落', 2)) throw new Error('no paragraph')
      const box = () => page.evaluate(() => { const p = [...document.querySelectorAll('.ProseMirror p')].find(e => e.offsetParent && e.textContent.startsWith('红色边框段落')); const s = getComputedStyle(p); return [s.borderTopStyle, s.borderTopWidth, s.borderTopColor, s.backgroundColor].join(' ') })
      const before = await box()
      const sub = async (name, item) => {
        await L.btn(page, '边框/底纹'); await page.waitForTimeout(600)
        await page.getByRole('menuitem').filter({ hasText: new RegExp('^' + name) }).filter({ visible: true }).first().hover(); await page.waitForTimeout(800)
        await page.locator(`[aria-label="${item}"], [title="${item}"]`).filter({ visible: true }).last().click(); await page.waitForTimeout(800)
      }
      await sub('样式', '双线'); const styled = await box()
      await sub('颜色', '#00b050'); const coloured = await box()
      await page.keyboard.press('Escape'); await page.waitForTimeout(300)
      const border = [styled, coloured]
      await page.getByRole('button', { name: '段落底纹' }).filter({ visible: true }).last().click(); await page.waitForTimeout(600)
      await page.locator('button[aria-label="#ffff00"]').filter({ visible: true }).first().click(); await page.waitForTimeout(800)
      return { before, border, after: await box() }
    },
    'C02-07': async (page, L) => {
      // 段落… → 换行和分页：关闭“与下段同页”、关闭“段中不分页”，给“填充行 10”加段前分页。
      const flip = async (text, label, on, nth = 0) => {
        if (!await L.clickText(page, text, 2, nth)) throw new Error('no paragraph ' + text)
        await paragraphDialog(page, L)
        await page.locator('#document-paragraph-tab-pagination').click(); await page.waitForTimeout(400)
        const was = await L.check(page, label, on)
        await L.dlgBtn(page, '确定'); await page.waitForTimeout(1000)
        return was
      }
      const keepNext = await flip('【与下段同页】', '与下段同页', false)
      const keepLines = await flip('【段中不分页】', '段中不分页', false)
      const breakBefore = await flip('填充行 10', '段前分页', true)
      return { keepNext, keepLines, breakBefore }
    },
    'C02-10': async (page, L) => {
      // 段落… → 缩进和间距 → 大纲级别：把“大纲 2 级：适用范围”改为级别 1，再看 视图 → 导航窗格。
      if (!await L.clickText(page, '大纲 2 级：适用范围', 3)) throw new Error('no paragraph')
      await paragraphDialog(page, L)
      const level = page.getByRole('dialog').filter({ visible: true }).last().getByLabel('大纲级别')
      const was = await level.evaluate(e => e.options[e.selectedIndex].text)
      await level.selectOption({ label: '级别 1' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1000)
      await page.locator('button,[role=tab]').filter({ hasText: /^视图$/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(700)
      await L.btn(page, '导航窗格'); await page.waitForTimeout(1500)
      await page.screenshot({ path: L.OUT + 'c0210-nav.png' })
      const nav = await page.evaluate(() => [...document.querySelectorAll('.document-outline-panel-list *')].filter(e => e.offsetParent && e.childElementCount === 0 && e.textContent.includes('大纲')).map(e => Math.round(e.getBoundingClientRect().left) + ':' + e.textContent.trim()).join(' | '))
      return { was, nav }
    },
  }

  return { file, ops }
})())

/** Operations for C03. */
FILES.push((() => {
  // C03 样式：常用探针的界面操作。
  const file = 'C03-样式.docx'

  /**
   * Open 开始 → 样式 → 样式窗格 → 在文档中, then the 修改 dialog of one style.
   * @param {any} page Page.
   * @param {any} L Helpers.
   * @param {string} name Style name.
   * @returns {Promise<void>}
   */
  async function modifyStyle(page, L, name) {
    if (!await page.getByText('在文档中', { exact: true }).filter({ visible: true }).count()) {
      await L.btn(page, '样式'); await page.waitForTimeout(800)
      await L.btn(page, '样式窗格'); await page.waitForTimeout(1200)
    }
    await page.screenshot({ path: L.OUT + 'c03-pane.png' })
    for (const tab of ['在文档中', '全部', '推荐']) {
      await page.getByText(tab, { exact: true }).filter({ visible: true }).last().click(); await page.waitForTimeout(800)
      const modify = page.getByRole('button', { name: '修改: ' + name, exact: true }).filter({ visible: true })
      if (await modify.count()) { await modify.first().click(); await page.waitForTimeout(1000); return }
    }
    throw new Error('no modify button for ' + name)
  }

  const ops = {
    'C03-01': async (page, L) => {
      await L.clickText(page, '继承层级 2', 3)
      await modifyStyle(page, L, '继承层级 2')
      const base = await page.getByRole('dialog').filter({ visible: true }).last().locator('select >> visible=true').nth(1).evaluate(e => [e.disabled, e.value, e.options[e.selectedIndex]?.text])
      await page.getByRole('dialog').filter({ visible: true }).last().locator('select[aria-label=字体]').selectOption({ label: '黑体' })
      await page.screenshot({ path: L.OUT + 'c0301-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1200)
      await L.btn(page, '关闭').catch(() => {})
      await L.clickText(page, '继承层级 3', 3)
      return { base, font3: await page.getByRole('combobox', { name: '字体' }).filter({ visible: true }).first().inputValue().catch(() => '') }
    },
    'C03-02': async (page, L) => {
      await L.clickText(page, '无样式段落', 2)
      await modifyStyle(page, L, 'Normal')
      const d = page.getByRole('dialog').filter({ visible: true }).last()
      const size = d.locator('input[type=number] >> visible=true').first()
      const was = await size.inputValue()
      await size.fill('12'); await size.press('Tab')
      const after = d.locator('input[type=number] >> visible=true').nth(2)
      const afterEnabled = await after.isEnabled()
      if (afterEnabled) { await after.fill('12'); await after.press('Tab') }
      await page.screenshot({ path: L.OUT + 'c0302-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1200)
      return { was, afterEnabled }
    },
    'C03-05': async (page, L) => {
      // Ctrl+Space (clear character formatting) is tried first; it leaves the runs unchanged, so 清除格式 follows.
      if (!await L.selectText(page, '标题 1 + 直接格式：红色、小三号')) throw new Error('select failed')
      await page.keyboard.press('Control+Space'); await page.waitForTimeout(800)
      await L.selectText(page, '标题 1 + 直接格式：红色、小三号')
      await L.btn(page, '清除格式'); await page.waitForTimeout(1000)
      await L.clickText(page, '标题 1 + 直接格式', 3)
      return 'cleared'
    },
  }

  return { file, ops }
})())

/** Operations for C04. */
FILES.push((() => {
  // C04 编号与列表：常用探针的界面操作。
  const file = 'C04-编号与列表.docx'

  /**
   * Visible menu entries, for the record.
   * @param {any} page Page.
   * @returns {Promise<string>} Labels joined by |.
   */
  const menu = page => page.evaluate(() => [...document.querySelectorAll('[role=menuitem],[role=menuitemradio],[role=option]')].filter(e => e.offsetParent).map(e => (e.getAttribute('aria-label') || e.innerText).trim()).join('|'))

  /**
   * Right-click the paragraph that holds the caret.
   * @param {any} page Page.
   * @returns {Promise<void>}
   */
  async function contextMenu(page) {
    const r = await page.evaluate(() => { const s = getSelection(); const e = s.anchorNode.parentElement.getBoundingClientRect(); return { x: e.left + 20, y: e.top + 5 } })
    await page.mouse.click(r.x, r.y, { button: 'right' }); await page.waitForTimeout(800)
  }

  const ops = {
    'C04-01': async (page, L) => {
      if (!await L.clickText(page, '适用范围', 4)) throw new Error('no item')
      await page.keyboard.press('End')
      await page.keyboard.press('Enter'); await page.waitForTimeout(300)
      await page.keyboard.type('新增条目'); await page.waitForTimeout(300)
      await page.keyboard.press('Home'); await page.keyboard.press('Tab'); await page.waitForTimeout(800)
      return 'inserted after 适用范围 and demoted with Tab'
    },
    'C04-02': async (page, L) => {
      if (!await L.clickText(page, '总则', 1)) throw new Error('no item')
      await L.btn(page, '编号样式'); await page.waitForTimeout(600)
      await page.getByText('定义新编号格式…').filter({ visible: true }).first().click(); await page.waitForTimeout(900)
      const d = page.getByRole('dialog').filter({ visible: true }).last()
      await d.locator('select >> visible=true').first().selectOption({ label: '一, 二, 三, ...' }).catch(async () => {
        const opts = await d.locator('select >> visible=true').first().evaluate(e => [...e.options].map(o => o.text))
        await d.locator('select >> visible=true').first().selectOption({ label: opts.find(t => t.startsWith('一')) })
      })
      await d.getByLabel('编号前的文字').fill('第')
      await d.getByLabel('编号后的文字').fill('、')
      const start = d.locator('input[type=number] >> visible=true').first()
      await start.fill('2'); await start.press('Tab')
      await page.screenshot({ path: L.OUT + 'c0402-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1000)
      return 'format 第%1、 一二三, start 2'
    },
    'C04-03': async (page, L) => {
      if (!await L.clickText(page, '标题之间的正文段落不参与编号', 3)) throw new Error('no paragraph')
      // Apply the document's own heading 2 from the styles pane (the gallery's 标题 2 is the built-in look).
      await L.btn(page, '样式'); await page.waitForTimeout(800)
      await L.btn(page, '样式窗格'); await page.waitForTimeout(1200)
      await page.getByText('在文档中', { exact: true }).filter({ visible: true }).last().click(); await page.waitForTimeout(800)
      await page.locator('button[title=应用]', { hasText: /^heading 2/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(1200)
      await L.btn(page, '关闭').catch(() => {})
      return 'applied heading 2 from the styles pane'
    },
    'C04-04': async (page, L) => {
      if (!await L.clickText(page, '继续编号：应为 4', 3)) throw new Error('no item')
      await contextMenu(page)
      await page.getByRole('menuitem', { name: '重新开始于 1' }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      return 'restart at 1 from context menu'
    },
    'C04-06': async (page, L) => {
      if (!await L.clickText(page, 'Wingdings 箭头', 3, 1)) throw new Error('no item')
      await L.btn(page, '项目符号样式'); await page.waitForTimeout(800)
      const items = await menu(page)
      await page.screenshot({ path: L.OUT + 'c0406-menu.png' })
      // The library cells carry no labels; the fifth cell of the first row is the filled diamond.
      const cell = await page.evaluate(() => {
        const h = [...document.querySelectorAll('*')].find(e => e.offsetParent && e.childElementCount === 0 && e.textContent.trim() === '项目符号库')
        let m = h.parentElement; while (m && m.querySelectorAll('button,[role=menuitem],[role=menuitemradio]').length < 10) m = m.parentElement
        const r = [...m.querySelectorAll('button,[role=menuitem],[role=menuitemradio]')].filter(e => e.offsetParent)[4].getBoundingClientRect()
        return { x: r.left + r.width / 2, y: r.top + r.height / 2 }
      })
      await page.mouse.click(cell.x, cell.y); await page.waitForTimeout(1000)
      return items
    },
    'C04-05': async (page, L) => {
      // 找“正规形式编号”入口：多级列表 → 定义新的多级列表…（逐级查看）、定义新的列表样式…、右键菜单。
      if (!await L.clickText(page, '第二级：应显示 1.1', 4)) throw new Error('no item')
      const found = {}
      await L.btn(page, '多级列表'); await page.waitForTimeout(600)
      await page.getByText('定义新的多级列表…').filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      const d = page.getByRole('dialog').filter({ visible: true }).last()
      const level = d.locator('select >> visible=true').first()
      for (const lv of ['1', '2', '3']) {
        await level.selectOption(lv); await page.waitForTimeout(400)
        found['多级列表 级别 ' + lv] = /正规形式/.test(await d.innerText())
      }
      await page.screenshot({ path: L.OUT + 'c0405-dlg.png' })
      await L.dlgBtn(page, '取消'); await page.waitForTimeout(500)
      await L.clickText(page, '第二级：应显示 1.1', 4)
      await L.btn(page, '多级列表'); await page.waitForTimeout(600)
      await page.getByText('定义新的列表样式…').filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      found['列表样式'] = /正规形式/.test(await page.evaluate(() => [...document.querySelectorAll('[role=dialog]')].filter(e => e.offsetParent).map(e => e.innerText).join(' ')))
      await page.screenshot({ path: L.OUT + 'c0405-style.png' })
      await page.keyboard.press('Escape'); await page.waitForTimeout(500)
      await L.clickText(page, '第二级：应显示 1.1', 4)
      await contextMenu(page)
      const items = await menu(page)
      found['右键菜单'] = /正规形式/.test(items)
      await page.keyboard.press('Escape')
      return { found, items }
    },
  }

  return { file, ops }
})())

/** Operations for C05. */
FILES.push((() => {
  // C05 页面与分节：常用探针的界面操作。
  const file = 'C05-页面与分节.docx'

  /**
   * Switch the ribbon to a tab.
   * @param {any} page Page.
   * @param {string} name Tab name.
   * @returns {Promise<void>}
   */
  async function ribbon(page, name) {
    await page.getByRole('button', { name, exact: true }).or(page.getByRole('tab', { name, exact: true })).filter({ visible: true }).first().click(); await page.waitForTimeout(700)
  }

  /**
   * Open 布局 → 页边距 → 自定义页边距… (the page setup dialog) and switch to one of its tabs.
   * @param {any} page Page.
   * @param {any} L Helpers.
   * @param {string} tab Tab id suffix: margins, paper, layout or grid.
   * @returns {Promise<any>} Dialog locator.
   */
  async function pageSetup(page, L, tab) {
    await ribbon(page, '布局')
    await L.btn(page, '页边距'); await page.waitForTimeout(500)
    await page.getByText('自定义页边距…').filter({ visible: true }).first().click(); await page.waitForTimeout(900)
    await page.locator('#document-page-setup-tab-' + tab).click(); await page.waitForTimeout(500)
    return page.getByRole('dialog').filter({ visible: true }).last()
  }

  /**
   * Pick a menu entry whose text starts with the label.
   * @param {any} page Page.
   * @param {string} label Text.
   * @returns {Promise<void>}
   */
  async function pick(page, label) {
    await page.getByRole('menuitem').or(page.getByRole('menuitemradio')).filter({ hasText: label }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
  }

  const ops = {
    'C05-01': async (page, L) => {
      if (!await L.clickText(page, '第 2 页：A4 横向', 3)) throw new Error('no landscape text')
      await ribbon(page, '布局'); await L.btn(page, '纸张方向'); await pick(page, '纵向')
      if (!await L.clickText(page, '第 3 页：B5', 3)) throw new Error('no B5 text')
      await ribbon(page, '布局'); await L.btn(page, '页面大小'); await pick(page, 'A4 纸')
      await ribbon(page, '开始')
      return 'portrait; A4'
    },
    'C05-02': async (page, L) => {
      if (!await L.clickText(page, '上边距 3.7 cm', 3)) throw new Error('no text')
      const d = await pageSetup(page, L, 'margins')
      const before = await Promise.all(['上', '下', '左', '右', '装订线'].map(n => d.getByLabel(n, { exact: true }).inputValue()))
      await d.getByLabel('上', { exact: true }).fill('3.5')
      await d.getByLabel('左', { exact: true }).fill('3')
      await d.getByLabel('装订线', { exact: true }).fill('1.2')
      await d.locator('select >> visible=true').first().selectOption({ label: '靠上' })
      await page.screenshot({ path: L.OUT + 'c0502-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1200)
      await ribbon(page, '开始')
      return { before }
    },
    'C05-03': async (page, L) => {
      if (!await L.clickText(page, '第 1 节：由', 3)) throw new Error('no section 1')
      const d = await pageSetup(page, L, 'layout')
      const start = d.locator('select >> visible=true').first()
      const was = await start.evaluate(e => e.options[e.selectedIndex].text)
      if (was === '接续本页') await start.selectOption({ label: '新建页' })
      await start.selectOption({ label: '接续本页' })
      await page.screenshot({ path: L.OUT + 'c0503-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1200)
      if (!await L.clickText(page, '第 4 节：由', 3)) throw new Error('no section 4')
      await page.keyboard.press('End')
      await ribbon(page, '布局'); await L.btn(page, '分隔符'); await pick(page, '奇数页')
      await ribbon(page, '开始')
      return { was }
    },
    'C05-04': async (page, L) => {
      // 布局 → 分栏 → 更多栏…：两栏节改为三栏并取消分隔线；再用 布局 → 分隔符 → 栏 插入分栏符。
      if (!await L.clickText(page, '【两栏】', 4)) throw new Error('no two-column text')
      await ribbon(page, '布局'); await L.btn(page, '分栏'); await pick(page, '更多栏')
      const d = page.getByRole('dialog').filter({ visible: true }).last()
      const count = d.locator('input[type=number] >> visible=true').first()
      const was = await count.inputValue()
      await d.getByRole('button', { name: '三栏', exact: true }).click(); await page.waitForTimeout(400)
      const line = await L.check(page, '分隔线', false)
      await page.screenshot({ path: L.OUT + 'c0504-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1200)
      // 分栏符插在该节第二段段首（第一段里这句话已出现两次）。
      if (!await L.clickText(page, '分栏把版心划分为若干等宽', 0, 2)) throw new Error('no second paragraph')
      await page.keyboard.press('Home')
      await ribbon(page, '布局'); await L.btn(page, '分隔符'); await pick(page, '栏')
      await ribbon(page, '开始')
      return { was, line }
    },
    'C05-05': async (page, L) => {
      // 页面设置 → 文档网格：每行字数 28 改 30，每页行数 22 改 24。
      if (!await L.clickText(page, '第三行文档网格', 3)) throw new Error('no grid text')
      const d = await pageSetup(page, L, 'grid')
      const nums = d.locator('input[type=number] >> visible=true')
      const was = [await nums.nth(0).inputValue(), await nums.nth(1).inputValue()]
      await nums.nth(0).fill('30'); await nums.nth(0).press('Tab')
      await nums.nth(1).fill('24'); await nums.nth(1).press('Tab')
      await page.screenshot({ path: L.OUT + 'c0505-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1200)
      await ribbon(page, '开始')
      return { was }
    },
    'C05-09': async (page, L) => {
      // 设计 → 水印 对话框：本页把文字水印改为“机密文件”；在图片水印页选“无水印”。
      if (!await L.clickText(page, '页面设置决定版心', 3)) throw new Error('no text page')
      await ribbon(page, '设计'); await L.btn(page, '水印'); await page.waitForTimeout(900)
      let d = page.getByRole('dialog').filter({ visible: true }).last()
      const text = d.locator('input[type=text], textarea').filter({ visible: true }).nth(1)
      const was = await text.inputValue()
      await text.fill('机密文件'); await page.waitForTimeout(300)
      await page.screenshot({ path: L.OUT + 'c0509-dlg1.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1500)
      await L.gotoProbe(page, 'C05-09'); await page.waitForTimeout(800)
      await page.screenshot({ path: L.OUT + 'c0509-a.png' })
      // 图片水印在第二页页眉里：双击页眉进入页眉编辑，单击页面中央的水印图片后按 Delete。
      if (!await L.editBand(page, '图片水印页。', 'header')) throw new Error('no picture page')
      let sheet = await L.sheetOf(page, '图片水印页。')
      await page.mouse.move(800, 600); await page.mouse.wheel(0, sheet.y + sheet.height / 2 - 560); await page.waitForTimeout(900)
      sheet = await L.sheetOf(page, '图片水印页。')
      const cx = sheet.x + sheet.width / 2, cy = sheet.y + sheet.height / 2
      await page.mouse.dblclick(cx, cy); await page.waitForTimeout(1200)
      await page.mouse.click(cx, cy); await page.waitForTimeout(900)
      await page.screenshot({ path: L.OUT + 'c0509-sel.png' })
      const picked = await page.evaluate(() => { const s = document.querySelector('.ProseMirror-selectednode'); return s ? s.tagName + '.' + String(s.className).slice(0, 60) : 'none' }) + ' / ' + (await L.labels(page)).filter(t => /页眉|图片|水印/.test(t)).slice(0, 12).join('|')
      await page.mouse.click(cx, cy, { button: 'right' }); await page.waitForTimeout(800)
      const ctx = await page.evaluate(() => [...document.querySelectorAll('[role=menuitem]')].filter(e => e.offsetParent).map(e => e.innerText.trim().split('\n')[0]).join('|'))
      await page.keyboard.press('Escape'); await page.waitForTimeout(300)
      await page.mouse.click(cx, cy); await page.waitForTimeout(600)
      await page.keyboard.press('Delete'); await page.waitForTimeout(1200)
      await page.screenshot({ path: L.OUT + 'c0509-del.png' })
      await L.btn(page, '关闭页眉和页脚').catch(() => {}); await page.waitForTimeout(800)
      const radios = [picked, ctx]
      return { was, radios }
    },
  }

  return { file, ops }
})())

/** Operations for C06. */
FILES.push((() => {
  // C06 页眉页脚与页码：常用探针的界面操作。
  const file = 'C06-页眉页脚与页码.docx'

  /**
   * Pick an entry of the open menu.
   * @param {any} page Page.
   * @param {string} label Entry text.
   * @returns {Promise<void>}
   */
  async function pick(page, label) {
    await page.getByRole('menuitem').filter({ hasText: label }).filter({ visible: true }).first().click(); await page.waitForTimeout(800)
  }

  /**
   * Leave header and footer editing through 页眉和页脚 → 关闭页眉和页脚.
   * @param {any} page Page.
   * @param {any} L Helpers.
   * @returns {Promise<void>}
   */
  async function closeBands(page, L) { await L.btn(page, '关闭页眉和页脚').catch(() => {}); await page.waitForTimeout(800) }

  /**
   * Text of the band being edited around the caret.
   * @param {any} page Page.
   * @returns {Promise<string>} Paragraph text.
   */
  const caretText = page => page.evaluate(() => { const n = getSelection().anchorNode; return (n?.nodeType === 3 ? n.parentElement : n)?.closest('p')?.textContent ?? '' })

  const ops = {
    'C06-01': async (page, L) => {
      if (!await L.editBand(page, '本探针跨 2 页。本节勾选', 'header')) throw new Error('no sheet')
      await page.keyboard.press('End'); await page.keyboard.type('（已修改）'); await page.waitForTimeout(600)
      const header = await caretText(page)
      await page.screenshot({ path: L.OUT + 'c0601-a.png' })
      await page.getByText('首页不同', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      await closeBands(page, L)
      return { header }
    },
    'C06-02': async (page, L) => {
      if (!await L.editBand(page, '本探针跨 2 页。文档勾选', 'footer')) throw new Error('no odd sheet')
      await page.keyboard.press('End'); await page.keyboard.type('（奇数页已修改）'); await page.waitForTimeout(600)
      const odd = await caretText(page)
      await closeBands(page, L)
      if (!await L.editBand(page, '第 2 页（偶数页）', 'footer')) throw new Error('no even sheet')
      await page.keyboard.press('End'); await page.keyboard.type('（偶数页已修改）'); await page.waitForTimeout(600)
      const even = await caretText(page)
      await page.screenshot({ path: L.OUT + 'c0602-a.png' })
      await closeBands(page, L)
      return { odd, even }
    },
    'C06-04': async (page, L) => {
      if (!await L.editBand(page, '本探针跨 4 页。第一节为前言', 'footer')) throw new Error('no sheet')
      const footer = await caretText(page)
      try {
        await L.btn(page, '页码'); await page.waitForTimeout(500)
        await pick(page, '设置页码格式')
        await page.waitForTimeout(600)
        const d = page.getByRole('dialog').filter({ visible: true }).last()
        const fmt = d.locator('select >> visible=true').first()
        const was = await fmt.evaluate(e => e.options[e.selectedIndex].text)
        await fmt.selectOption({ index: 0 })
        await d.locator('input[type=radio] >> visible=true').nth(1).check()
        const start = d.locator('input[type=number]').filter({ visible: true }).first()
        await start.fill('5'); await start.press('Tab')
        await page.screenshot({ path: L.OUT + 'c0604-dlg.png' })
        await L.dlgBtn(page, '确定'); await page.waitForTimeout(1000)
        return { footer, was }
      } finally {
        await page.keyboard.press('Escape'); await page.waitForTimeout(300)
        await closeBands(page, L)
      }
    },
    'C06-05': async (page, L) => {
      if (!await L.editBand(page, '本探针跨 2 页。页脚为', 'footer')) throw new Error('no sheet')
      await page.keyboard.press('End'); await page.keyboard.press('Enter'); await page.keyboard.type('第 ')
      await L.btn(page, '页码'); await pick(page, '插入页码')
      await page.keyboard.type(' 页 共 ')
      await L.btn(page, '页码'); await pick(page, '总页数')
      await page.keyboard.type(' 页'); await page.waitForTimeout(600)
      const footer = await caretText(page)
      await page.screenshot({ path: L.OUT + 'c0605-a.png' })
      await closeBands(page, L)
      return { footer }
    },
    'C06-03': async (page, L) => {
      // 第二节页眉：页眉和页脚 → 取消“链接到前一节”，在页眉末尾输入文字，再重新勾选“链接到前一节”。
      if (!await L.editBand(page, '第二节：页眉沿用第一节', 'header')) throw new Error('no sheet')
      const link = page.getByRole('checkbox', { name: '链接到前一节' }).or(page.getByLabel('链接到前一节')).filter({ visible: true }).first()
      const was = await link.isChecked().catch(() => null)
      await page.getByText('链接到前一节', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      const unlinked = await link.isChecked().catch(() => null)
      await page.keyboard.press('End'); await page.keyboard.type('（第二节已断开）'); await page.waitForTimeout(600)
      const header = await caretText(page)
      await page.screenshot({ path: L.OUT + 'c0603-a.png' })
      await page.getByText('链接到前一节', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      const dialog = await L.dialogControls(page)
      await page.screenshot({ path: L.OUT + 'c0603-b.png' })
      if (dialog !== 'no dialog') { await L.dlgBtn(page, '确定').catch(() => L.dlgBtn(page, '是')).catch(() => {}); await page.waitForTimeout(800) }
      const relinked = await link.isChecked().catch(() => null)
      const after = await caretText(page)
      await closeBands(page, L)
      return { was, unlinked, header, dialog: dialog.slice(0, 300), relinked, after }
    },
    'C06-06': async (page, L) => {
      // 页眉编辑：把嵌入图片 A 拖到页眉行首；把表格“公开”单元格改为“公开（已改）”。
      if (!await L.editBand(page, '页眉中依次包含', 'header')) throw new Error('no sheet')
      const pic = await page.evaluate(() => {
        const i = [...document.querySelectorAll('article.page-sheet img')].find(e => { const r = e.getBoundingClientRect(); return !e.classList.contains('ProseMirror-separator') && r.width > 20 && r.top > 200 && r.bottom < 950 && e.closest('p')?.textContent.includes('嵌入图片与表格的页眉') })
        if (!i) return null
        const p = i.closest('p'); const w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); const n = w.nextNode()
        const r = document.createRange(); r.setStart(n, 0); r.setEnd(n, 1); const t = r.getBoundingClientRect(); const b = i.getBoundingClientRect()
        return { x: b.left + b.width / 2, y: b.top + b.height / 2, tx: t.left + 1, ty: t.top + t.height / 2 }
      })
      if (!pic) throw new Error('no header picture')
      const order = () => page.evaluate(() => { const p = [...document.querySelectorAll('article.page-sheet p')].find(e => { const r = e.getBoundingClientRect(); return r.top > 200 && r.bottom < 950 && e.textContent.includes('嵌入图片与表格的页眉') }); return p ? [...p.childNodes].map(n => n.nodeName === 'IMG' || n.querySelector?.('img:not(.ProseMirror-separator)') ? '[IMG]' : n.textContent).join('') : '' })
      const was = await order()
      // 页眉图片渲染为段末不可拖动的部件：单击只出现缩放手柄，拖动与剪切都不移动它。
      await page.mouse.click(pic.x, pic.y); await page.waitForTimeout(700)
      const selected = await page.evaluate(() => !!document.querySelector('[data-testid=sheet-band-story-picture][data-selected=true]'))
      await page.mouse.move(pic.x, pic.y); await page.mouse.down()
      await page.mouse.move((pic.x + pic.tx) / 2, pic.ty, { steps: 8 }); await page.mouse.move(pic.tx, pic.ty, { steps: 8 }); await page.mouse.up()
      await page.waitForTimeout(1200)
      const moved = (await order()).startsWith('[IMG]') || (await order()).trim().startsWith('[IMG]')
      // 单元格：点在“公开”两个字上，End 后输入。
      const cell = await page.evaluate(() => { const td = [...document.querySelectorAll('article.page-sheet td')].find(e => { const r = e.getBoundingClientRect(); return r.top > 200 && r.bottom < 950 && e.textContent.trim() === '公开' }); if (!td) return null; const w = document.createTreeWalker(td, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode()) && !n.textContent.includes('公开')); if (!n) return null; const r = document.createRange(); const i = n.textContent.indexOf('公开'); r.setStart(n, i); r.setEnd(n, i + 2); const b = r.getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2 } })
      if (!cell) throw new Error('no header cell')
      await page.mouse.click(cell.x, cell.y); await page.waitForTimeout(400); await page.keyboard.press('End'); await page.keyboard.type('（已改）'); await page.waitForTimeout(600)
      await page.screenshot({ path: L.OUT + 'c0606-a.png' })
      const cells = await page.evaluate(() => [...document.querySelectorAll('article.page-sheet td')].filter(e => { const r = e.getBoundingClientRect(); return r.top > 200 && r.bottom < 950 }).map(e => e.textContent.trim()).slice(0, 4).join('|'))
      await closeBands(page, L)
      return { was, selected, moved, order: await order(), cells }
    },
    'C06-07': async (page, L) => {
      // 页眉编辑：页眉和页脚 → 页眉距顶端改 2 厘米；开始 → 边框/底纹 → 样式把页眉下边框改为单线 1.5 pt。
      if (!await L.editBand(page, '本节页眉与页脚距页面边界均为', 'header')) throw new Error('no sheet')
      const dist = page.getByLabel('页眉距顶端').filter({ visible: true }).first()
      const was = await dist.inputValue()
      await dist.fill('2'); await dist.press('Enter'); await page.waitForTimeout(1000)
      const hp = await page.evaluate(() => { const p = [...document.querySelectorAll('article.page-sheet p')].find(e => { const r = e.getBoundingClientRect(); return r.top > 0 && r.bottom < 950 && e.textContent.includes('本节页眉与页脚距页面边界均为') }); if (!p) return null; const w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); const n = w.nextNode(); const r = document.createRange(); r.setStart(n, 0); r.setEnd(n, 1); const b = r.getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2 } })
      if (hp) { await page.mouse.click(hp.x, hp.y); await page.waitForTimeout(400) }
      const header = await caretText(page)
      const border = () => page.evaluate(() => { const n = getSelection().anchorNode; const p = (n?.nodeType === 3 ? n.parentElement : n)?.closest('p'); if (!p) return ''; const s = getComputedStyle(p); return [s.borderBottomStyle, s.borderBottomWidth, s.borderBottomColor].join(' ') })
      const b0 = await border()
      await page.locator('button,[role=tab]').filter({ hasText: /^开始$/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(600)
      await L.btn(page, '边框/底纹'); await page.waitForTimeout(600)
      await page.getByRole('menuitem').filter({ hasText: /^样式/ }).filter({ visible: true }).first().hover(); await page.waitForTimeout(800)
      await page.locator('[aria-label="单线, 1.5 pt"], [title="单线, 1.5 pt"]').filter({ visible: true }).last().click(); await page.waitForTimeout(900)
      await page.keyboard.press('Escape')
      const b1 = await border()
      await page.screenshot({ path: L.OUT + 'c0607-a.png' })
      await page.locator('button,[role=tab]').filter({ hasText: /^页眉和页脚$/ }).filter({ visible: true }).first().click().catch(() => {}); await page.waitForTimeout(600)
      const now = await page.getByLabel('页眉距顶端').filter({ visible: true }).first().inputValue().catch(() => '')
      await closeBands(page, L)
      return { was, now, header, b0, b1 }
    },
  }

  return { file, ops }
})())

/** Operations for C07. */
FILES.push((() => {
  // C07 表格：常用探针的界面操作。
  const file = 'C07-表格.docx'

  /**
   * Switch the ribbon to a tab such as 表格布局.
   * @param {any} page Page.
   * @param {string} name Tab name.
   * @returns {Promise<void>}
   */
  const tab = async (page, name) => { await page.getByRole('button', { name, exact: true }).or(page.getByRole('tab', { name })).filter({ visible: true }).first().click(); await page.waitForTimeout(600) }

  /**
   * Pick an entry of the open menu.
   * @param {any} page Page.
   * @param {string} label Entry text.
   * @returns {Promise<void>}
   */
  const pick = async (page, label) => { await page.getByRole('menuitem').filter({ hasText: label }).filter({ visible: true }).first().click(); await page.waitForTimeout(900) }

  /**
   * Rect of the table cell holding a text inside the current probe.
   * @param {any} page Page.
   * @param {string} text Cell text prefix.
   * @returns {Promise<{x:number,y:number,r:number,b:number,l:number,t:number}|null>} Cell rect.
   */
  const cell = (page, text) => page.evaluate(text => {
    const editor = [...document.querySelectorAll('.ProseMirror')].find(e => e.offsetParent)
    const td = [...editor.querySelectorAll('td,th')].find(c => c.textContent.trim().startsWith(text))
    if (!td) return null
    const b = td.getBoundingClientRect()
    return { x: b.left + b.width / 2, y: b.top + b.height / 2, l: b.left, r: b.right, t: b.top, b: b.bottom }
  }, text)

  /**
   * Shape of the first table after a cell text: row and cell counts.
   * @param {any} page Page.
   * @param {string} text Cell text prefix.
   * @returns {Promise<string>} Rows as cell counts.
   */
  const shape = (page, text) => page.evaluate(text => {
    const editor = [...document.querySelectorAll('.ProseMirror')].find(e => e.offsetParent)
    const td = [...editor.querySelectorAll('td,th')].find(c => c.textContent.trim().startsWith(text))
    const t = td?.closest('table')
    return t ? [...t.rows].map(r => [...r.cells].map(c => c.textContent.trim().slice(0, 6) + (c.colSpan > 1 ? '*' + c.colSpan : '') + (c.rowSpan > 1 ? '^' + c.rowSpan : '')).join('|')).join(' / ') : ''
  }, text)

  /**
   * Open 表格属性 → 行 and set the repeat-header checkbox.
   * @param {any} page Page.
   * @param {any} L Helpers.
   * @param {boolean} on Desired state.
   * @returns {Promise<boolean>} State before the change.
   */
  async function repeatHeader(page, L, on) {
    await page.getByText('表格属性', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(900)
    await page.locator('button').filter({ hasText: /^行$/ }).filter({ visible: true }).last().click(); await page.waitForTimeout(500)
    const box = page.getByLabel('在各页顶端以标题行形式重复出现').filter({ visible: true }).first()
    const was = await box.isChecked()
    await box.setChecked(on)
    await page.screenshot({ path: L.OUT + `c0702-dlg-${on}.png` })
    await L.dlgBtn(page, '确定'); await page.waitForTimeout(1200)
    return was
  }

  const ops = {
    'C07-01': async (page, L) => {
      const before = await shape(page, '第一行五列')
      await L.clickText(page, '纵向合并 3 行', 2)
      await tab(page, '表格布局')
      await L.btn(page, '拆分'); await pick(page, '拆分已合并单元格')
      await page.waitForTimeout(800)
      const split = await shape(page, '第一行五列')
      const a = await cell(page, 'D2'), b = await cell(page, 'E2')
      await page.mouse.click(a.x, a.y); await page.waitForTimeout(300)
      await page.keyboard.down('Shift'); await page.mouse.click(b.x, b.y); await page.keyboard.up('Shift'); await page.waitForTimeout(600)
      await tab(page, '表格布局')
      await page.locator('button').filter({ hasText: /^合并$/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(800)
      return { before, split, merged: await shape(page, '第一行五列') }
    },
    'C07-02': async (page, L) => {
      await L.clickText(page, 'Status', 6)
      await tab(page, '表格布局')
      await L.btn(page, '插入'); await pick(page, '在下方插入行')
      const rows = await shape(page, '序号')
      await L.clickText(page, '序号', 1)
      await tab(page, '表格布局')
      const was = await repeatHeader(page, L, false)
      await page.screenshot({ path: L.OUT + 'c0702-off.png' })
      await L.clickText(page, '序号', 1)
      await tab(page, '表格布局')
      await repeatHeader(page, L, true)
      return { rows: rows.split(' / ').slice(0, 4).join(' / '), was }
    },
    'C07-07': async (page, L) => {
      const a = await cell(page, '固定列宽')
      const w0 = a.r - a.l
      await page.mouse.move(a.r, a.y); await page.waitForTimeout(300)
      await page.mouse.down(); await page.mouse.move(a.r + 30, a.y, { steps: 8 }); await page.mouse.move(a.r + 60, a.y, { steps: 8 }); await page.mouse.up()
      await page.waitForTimeout(800)
      const a1 = await cell(page, '固定列宽')
      await page.mouse.click(a1.x, a1.y); await page.waitForTimeout(300)
      await page.mouse.click(a1.x, a1.y, { button: 'right' }); await page.waitForTimeout(600)
      await page.getByRole('menuitem').filter({ hasText: '自动调整' }).filter({ visible: true }).first().hover(); await page.waitForTimeout(600)
      await pick(page, '根据内容调整表格')
      const a2 = await cell(page, '固定列宽')
      return { w0, dragged: a1.r - a1.l, fitted: a2.r - a2.l }
    },
    'C07-09': async (page, L) => {
      await L.clickText(page, '四边无边框', 2)
      await tab(page, '表设计')
      await L.btn(page, '表格边框'); await page.waitForTimeout(500)
      await pick(page, '外侧框线')
      await L.btn(page, '单元格底纹'); await page.waitForTimeout(600)
      await page.screenshot({ path: L.OUT + 'c0709-menu.png' })
      // 标准颜色第 4 格为黄色。
      const sw = await page.evaluate(() => {
        const h = [...document.querySelectorAll('div')].find(e => e.offsetParent && e.textContent.trim() === '标准颜色' && e.children.length === 0)
        const items = [...h.nextElementSibling.querySelectorAll('button,[role=button],[role=option],[title],[aria-label]')]
        const e = items[3]; const r = e.getBoundingClientRect()
        return { x: r.left + r.width / 2, y: r.top + r.height / 2, html: e.outerHTML.slice(0, 160) }
      })
      await page.mouse.click(sw.x, sw.y); await page.waitForTimeout(800)
      console.log('swatch', sw.html)
      return await page.evaluate(() => {
        const td = [...document.querySelectorAll('.ProseMirror td')].find(c => c.offsetParent && c.textContent.trim().startsWith('四边无边框'))
        const s = getComputedStyle(td); return { bg: s.backgroundColor, border: [s.borderTopStyle, s.borderTopWidth, s.borderLeftStyle].join(' ') }
      })
    },
    'C07-05': async (page, L) => {
      // 斜线表头：在“部门”后追加文字。“斜下框线”只会再画一次斜线，没有单独去掉斜线的入口，
      // 只能先对该单元格用“无框线”清掉全部框线，再用“外侧框线”补回四边。
      if (!await L.clickText(page, '部门', 2, 1)) throw new Error('no header cell')
      await page.keyboard.type('（改）'); await page.waitForTimeout(500)
      for (const item of ['无框线', '外侧框线']) {
        await tab(page, '表设计')
        await L.btn(page, '表格边框'); await page.waitForTimeout(500)
        await page.locator('[role^=menuitem]').filter({ hasText: new RegExp('^' + item + '$') }).filter({ visible: true }).first().click(); await page.waitForTimeout(900)
      }
      await page.screenshot({ path: L.OUT + 'c0705-a.png' })
      return { first: await shape(page, '季度') }
    },
    'C07-06': async (page, L) => {
      // 第二个表格：“顶端对齐”单元格改为底端对齐、文字方向改为竖排；第一个表格单独设置左边距的单元格改为 0.5 厘米。
      const menu = () => page.evaluate(() => [...document.querySelectorAll('[role=menuitem],[role=menuitemradio],[role=menuitemcheckbox]')].filter(e => e.offsetParent).map(e => (e.getAttribute('aria-label') || e.innerText).trim().replace(/\s+/g, ' ')).join('|'))
      if (!await L.clickText(page, '顶端对齐', 0)) throw new Error('no cell')
      await tab(page, '表格布局')
      await page.locator('[aria-label="底端 · 左对齐"], [title="底端 · 左对齐"]').filter({ visible: true }).first().click(); await page.waitForTimeout(700)
      await page.locator('button').filter({ hasText: /^\s*文字方向\s*$/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(600)
      const directions = await menu()
      await page.locator('[role^=menuitem]').filter({ hasText: /竖排|垂直|旋转 90/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(800)
      const v = await page.evaluate(() => { const td = [...document.querySelectorAll('.ProseMirror td')].find(c => c.offsetParent && c.textContent.trim().startsWith('顶端对齐')); const s = getComputedStyle(td); return [s.verticalAlign, s.writingMode, getComputedStyle(td.firstElementChild || td).writingMode].join(' ') })
      // 单元格边距：表格属性 → 单元格 → 选项… 取消“与整张表格相同”，左边距填 0.5。
      if (!await L.clickText(page, '本单元格单独设置', 0)) throw new Error('no margin cell')
      await tab(page, '表格布局')
      await page.getByText('表格属性', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(900)
      await page.locator('button').filter({ hasText: /^单元格$/ }).filter({ visible: true }).last().click(); await page.waitForTimeout(500)
      await page.getByRole('button', { name: /^选项/ }).filter({ visible: true }).last().click(); await page.waitForTimeout(700)
      const box = page.getByLabel('与整张表格相同').filter({ visible: true }).first()
      const same = await box.isChecked().catch(() => null)
      if (same) { await page.getByText('与整张表格相同', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(400) }
      // “单元格选项”里的四个边距框依次为上、下、左、右。
      const fields = await page.evaluate(() => {
        const h = [...document.querySelectorAll('*')].find(e => e.childElementCount === 0 && e.textContent.trim() === '单元格选项' && e.offsetParent)
        let d = h; while (d && d.querySelectorAll('input[type=text]').length < 4) d = d.parentElement
        return d ? [...d.querySelectorAll('input[type=text]')].map(i => { const b = i.getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2, v: i.value, off: i.disabled } }) : []
      })
      await page.screenshot({ path: L.OUT + 'c0706-margins.png' })
      if (fields.length < 4) throw new Error('no margin fields')
      await page.mouse.click(fields[2].x, fields[2].y); await page.keyboard.press('ControlOrMeta+A'); await page.keyboard.type('0.5'); await page.waitForTimeout(300)
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(600)
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1000)
      return { directions, v, same, fields: fields.map(f => f.v + (f.off ? '(off)' : '')).join(' ') }
    },
    'C07-10': async (page, L) => {
      // 居中表格改为右对齐；左缩进表格的缩进由 1.48 改为 2 厘米，均经 表格属性 → 表格。
      const props = async name => {
        const c = await cell(page, name)
        await page.mouse.click(c.x, c.y); await page.waitForTimeout(400)
        await tab(page, '表格布局')
        await page.getByText('表格属性', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(900)
        await page.locator('button').filter({ hasText: /^表格$/ }).filter({ visible: true }).last().click(); await page.waitForTimeout(500)
      }
      const left = c => page.evaluate(t => { const td = [...document.querySelectorAll('.ProseMirror td')].find(x => x.offsetParent && x.textContent.trim().startsWith(t)); return Math.round(td.closest('table').getBoundingClientRect().left) }, c)
      const x0 = await left('居中')
      await props('居中')
      await page.locator('input[type=radio][value=right]').filter({ visible: true }).last().check({ force: true }); await page.waitForTimeout(300)
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1000)
      const x1 = await left('居中')
      const i0 = await left('左缩进')
      await props('左缩进')
      const indent = page.locator('input[type=number]').filter({ visible: true }).first()
      const was = await indent.inputValue()
      await indent.fill('2'); await page.waitForTimeout(300)
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1000)
      return { center: [x0, x1], was, indent: [i0, await left('左缩进')] }
    },
    'C07-11': async (page, L) => {
      // 不规则表格：在“2-2”右侧插入一列，再删除“5-1”单元格（删除单元格… 对话框选右侧单元格左移）。
      const before = await shape(page, '1-1')
      const a = await cell(page, '2-2')
      await page.mouse.click(a.x, a.y); await page.waitForTimeout(400)
      await tab(page, '表格布局')
      await L.btn(page, '插入'); await pick(page, '在右侧插入列')
      const inserted = await shape(page, '1-1')
      if (!await L.clickText(page, '5-1', 0)) throw new Error('no 5-1')
      await tab(page, '表格布局')
      await L.btn(page, '删除'); await pick(page, '删除单元格')
      const dialog = await L.dialogControls(page)
      await page.screenshot({ path: L.OUT + 'c0711-del.png' })
      // 表格含合并单元格时“右侧单元格左移”“下方单元格上移”不可选，只剩删除整行/整列，此时取消。
      const shift = page.locator('input[type=radio][value=shiftLeft]').filter({ visible: true }).first()
      const shiftEnabled = await shift.isEnabled().catch(() => false)
      if (shiftEnabled) { await shift.check({ force: true }); await L.dlgBtn(page, '确定') } else await L.dlgBtn(page, '取消')
      await page.waitForTimeout(1000)
      return { before, inserted, shiftEnabled, dialog: dialog.split('\n').filter(l => /INPUT|radio/i.test(l)).join(' / ').slice(0, 300), after: await shape(page, '1-1') }
    },
  }

  return { file, ops }
})())

/** Operations for C08. */
FILES.push((() => {
  // C08 图片与绘图：常用探针的界面操作。
  const file = 'C08-图片与绘图.docx'
  const REPLACE = OUT + 'replace.png'

  /**
   * Visible images of the editor with their rects.
   * @param {any} page Page.
   * @returns {Promise<Array<{x:number,y:number,w:number,h:number,src:string}>>} Images.
   */
  const images = page => page.evaluate(() => [...document.querySelectorAll('.ProseMirror img')].filter(e => e.offsetParent && e.getBoundingClientRect().width > 20).map(e => { const b = e.getBoundingClientRect(); return { x: b.left, y: b.top, w: b.width, h: b.height, src: e.src.slice(-40) } }))

  /**
   * Menu entries currently visible.
   * @param {any} page Page.
   * @returns {Promise<string>} Entries joined by |.
   */
  const menu = page => page.evaluate(() => [...document.querySelectorAll('[role=menuitem],[role=menuitemradio],[role=option],[role=menuitemcheckbox]')].filter(e => e.offsetParent).map(e => e.innerText.trim().replace(/\s+/g, ' ')).join('|'))

  /**
   * Pick an entry of the open menu.
   * @param {any} page Page.
   * @param {string} label Entry text.
   * @returns {Promise<void>}
   */
  const pick = async (page, label) => { await page.getByRole('menuitem').or(page.getByRole('menuitemradio')).filter({ hasText: label }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000) }

  /**
   * Top-left of the first line of the paragraph starting with a marker.
   * @param {any} page Page.
   * @param {string} text Marker text.
   * @returns {Promise<{x:number,y:number}|null>} Position.
   */
  const lineStart = (page, text) => page.evaluate(text => {
    const p = [...document.querySelectorAll('.ProseMirror p')].find(e => e.offsetParent && e.textContent.includes(text))
    if (!p) return null
    const w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT)
    const n = w.nextNode(); if (!n) return null
    const r = document.createRange(); r.setStart(n, 0); r.setEnd(n, 1); const b = r.getBoundingClientRect()
    return { x: Math.round(b.left), y: Math.round(b.top) }
  }, text)

  /**
   * Visible drawing shapes near the current probe.
   * @param {any} page Page.
   * @returns {Promise<{x:number,y:number,t:string}[]>} Shape centres and text.
   */
  const shapes = page => page.evaluate(() => [...document.querySelectorAll('[class*=DocumentShapeBlock_shape]')].filter(e => { const b = e.getBoundingClientRect(); return b.top > 180 && b.top < 950 }).map(e => { const b = e.getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2, t: e.innerText.trim().slice(0, 10) } }))

  /**
   * Open the arrow half of a split ribbon button on the 形状格式 tab.
   * @param {any} page Page.
   * @param {string} name Button label.
   * @returns {Promise<void>}
   */
  const dropdown = async (page, name) => {
    const b = page.getByRole('button', { name, exact: true }).filter({ visible: true })
    // 选中对象后功能区不一定自动切到“形状格式”。
    if (await b.count() < 2) { await page.locator('button,[role=tab]').filter({ hasText: /^形状格式$/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(600) }
    await b.nth(1).click(); await page.waitForTimeout(700)
  }

  /**
   * Pick a colour cell of the open palette.
   * @param {any} page Page.
   * @param {string} hex Colour as #rrggbb.
   * @returns {Promise<void>}
   */
  const swatch = async (page, hex) => { await page.locator(`[role=gridcell][aria-label="${hex}"], [title="${hex}"]`).filter({ visible: true }).first().click(); await page.waitForTimeout(900) }

  const ops = {
    'C08-01': async (page, L) => {
      const big = (await images(page)).find(i => i.w > 300)
      await page.mouse.click(big.x + big.w / 2, big.y + big.h / 2); await page.waitForTimeout(700)
      const h = await page.evaluate(() => [...document.querySelectorAll('.note-editor-image-handle')].filter(e => e.offsetParent).map(e => { const b = e.getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2 } }).sort((a, b) => (b.x + b.y) - (a.x + a.y))[0])
      await page.mouse.move(h.x, h.y); await page.mouse.down(); await page.mouse.move(h.x - 60, h.y - 45, { steps: 8 }); await page.mouse.move(h.x - 120, h.y - 90, { steps: 8 }); await page.mouse.up()
      await page.waitForTimeout(1000)
      const resized = (await images(page)).find(i => Math.abs(i.x - big.x) < 5 || Math.abs(i.y - big.y) < 5)
      await page.mouse.click(resized.x + resized.w / 2, resized.y + resized.h / 2, { button: 'right' }); await page.waitForTimeout(700)
      const item = page.getByRole('menuitem').filter({ hasText: '更改图片' }).filter({ visible: true }).first()
      await item.hover(); await page.waitForTimeout(700)
      const sub = await menu(page)
      const chooser = page.waitForEvent('filechooser', { timeout: 10000 })
      const fromFile = page.getByRole('menuitem').filter({ hasText: /文件|本地|此设备/ }).filter({ visible: true }).first()
      if (await fromFile.count()) await fromFile.click(); else await item.click()
      await (await chooser).setFiles(REPLACE)
      await page.waitForTimeout(3000)
      const after = (await images(page)).filter(i => i.w > 100).map(i => `${Math.round(i.w)}x${Math.round(i.h)} ${i.src}`)
      return { before: `${big.w}x${big.h} ${big.src}`, resized: `${resized.w}x${resized.h}`, sub, after }
    },
    'C08-02': async (page, L) => {
      const mark = await lineStart(page, '【四周型】')
      const img = (await images(page)).find(i => Math.abs(i.y - mark.y) < 40 && i.x < mark.x)
      await page.mouse.click(img.x + img.w / 2, img.y + img.h / 2); await page.waitForTimeout(700)
      await L.btn(page, '自动换行'); await page.waitForTimeout(600)
      const options = await menu(page)
      await pick(page, '上下型')
      const wrapped = await lineStart(page, '【四周型】')
      const img2 = (await images(page)).find(i => Math.abs(i.w - img.w) < 3 && Math.abs(i.x - img.x) < 30)
      await page.mouse.click(img2.x + img2.w / 2, img2.y + img2.h / 2); await page.waitForTimeout(500)
      await page.mouse.move(img2.x + img2.w / 2, img2.y + img2.h / 2); await page.mouse.down()
      await page.mouse.move(img2.x + img2.w / 2 + 100, img2.y + img2.h / 2 + 30, { steps: 10 }); await page.mouse.move(img2.x + img2.w / 2 + 200, img2.y + img2.h / 2 + 60, { steps: 10 }); await page.mouse.up()
      await page.waitForTimeout(1200)
      const moved0 = (await images(page)).find(i => Math.abs(i.w - img.w) < 3 && i.y > img2.y - 200 && i.y < img2.y + 300)
      const moved = moved0 && [moved0.x, moved0.y]
      const after = await lineStart(page, '【四周型】')
      await page.waitForTimeout(3000)
      await L.gotoProbe(page, 'C08-02')
      const judge = await lineStart(page, '判定：四周型')
      return { options, img: [img.x, img.y], mark, wrapped, img2: [img2.x, img2.y], moved, after, judge }
    },
    'C08-08': async (page, L) => {
      // 浮动文本框：在第一段末尾输入文字；选中文本框边框后，形状轮廓选标准红色。
      // 只取点得到的那份文本框（页面上可能另有被正文遮住的副本）。
      const t = await page.evaluate(() => {
        for (const e of document.querySelectorAll('.mrnote-text-box')) {
          if (!e.innerText.includes('浮动文本框')) continue
          const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode()) && !n.data.includes('第一段加粗'));
          if (!n) continue
          const g = document.createRange(); const i = n.data.indexOf('加粗'); g.setStart(n, i); g.setEnd(n, i + 2); const b = g.getBoundingClientRect()
          const p = { x: b.right, y: b.top + b.height / 2 }
          if (document.elementFromPoint(p.x - 4, p.y)?.closest('.mrnote-text-box') === e) return p
        }
        return null
      })
      if (!t) throw new Error('no text box')
      const inBox = () => page.evaluate(() => { const a = getSelection().anchorNode; const el = a?.nodeType === 3 ? a.parentElement : a; return !!el?.closest('.mrnote-text-box') })
      await page.mouse.click(t.x - 4, t.y); await page.waitForTimeout(600)
      if (!await inBox()) { await page.mouse.click(t.x - 4, t.y); await page.waitForTimeout(800) }
      // 单击框内文字有时会把光标落到环绕的正文里，此时不输入，只记录。
      const typed = await inBox()
      if (typed) {
        await page.keyboard.press('End'); await page.keyboard.type('（新增）'); await page.waitForTimeout(700)
      }
      await page.mouse.click(250, 700); await page.waitForTimeout(500)
      await L.gotoProbe(page, 'C08-08')
      const edge = await page.evaluate(() => { const e = [...document.querySelectorAll('.mrnote-text-box')].find(x => x.innerText.includes('浮动文本框')); const g = e.querySelector('.mrnote-text-box__edge') || e; const b = g.getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2 } })
      await page.mouse.click(edge.x, edge.y); await page.waitForTimeout(800)
      // 单击边框才会选中文本框本身；功能区未出现“形状格式”时改点左边框中点再试。
      const fmt = page.locator('button,[role=tab]').filter({ hasText: /^形状格式$/ }).filter({ visible: true }).first()
      for (let i = 0; i < 3 && !await fmt.isVisible(); i++) {
        await page.waitForTimeout(1500)
        if (await fmt.isVisible()) break
        const side = await page.evaluate(i => { const e = [...document.querySelectorAll('.mrnote-text-box')].find(x => x.innerText.includes('浮动文本框')); const b = e.getBoundingClientRect(); return i % 2 ? { x: b.left + 1, y: b.top + b.height / 2 } : { x: b.left + b.width / 3, y: b.top + 1 } }, i)
        await page.mouse.click(side.x, side.y); await page.waitForTimeout(1000)
      }
      await dropdown(page, '形状轮廓'); await swatch(page, '#ff0000')
      await page.mouse.click(250, 700); await page.waitForTimeout(600)
      return await page.evaluate(typed => { const e = [...document.querySelectorAll('.mrnote-text-box')].find(x => x.innerText.includes('浮动文本框')); const f = e.querySelector('.mrnote-text-box__frame') || e; const s = getComputedStyle(f); return { typed, text: e.innerText.slice(0, 60), border: [s.borderTopStyle, s.borderTopColor, s.outlineColor].join(' ') } }, typed)
    },
    'C08-05': async (page, L) => {
      // 选中“纯色填充”矩形：形状填充下拉选标准红色，形状轮廓 → 虚线选一种短划线，双击形状后在形状内输入文字。
      const s0 = (await shapes(page))[0]
      await page.mouse.click(s0.x, s0.y); await page.waitForTimeout(800)
      await dropdown(page, '形状填充'); await swatch(page, '#ff0000')
      await L.gotoProbe(page, 'C08-05')
      const s1 = (await shapes(page))[0]
      await page.mouse.click(s1.x, s1.y); await page.waitForTimeout(600)
      await dropdown(page, '形状轮廓')
      await page.locator('[role^=menuitem]').filter({ hasText: /^虚线/ }).filter({ visible: true }).first().hover(); await page.waitForTimeout(700)
      const dashes = await menu(page)
      await page.locator('[role^=menuitem]').filter({ hasText: /短划线|划线/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(900)
      await L.gotoProbe(page, 'C08-05')
      const s2 = (await shapes(page))[0]
      await page.mouse.dblclick(s2.x, s2.y); await page.waitForTimeout(900)
      await page.keyboard.press('End'); await page.keyboard.type('（新）'); await page.waitForTimeout(700)
      await page.mouse.click(250, 700); await page.waitForTimeout(600)
      await L.gotoProbe(page, 'C08-05')
      return { dashes: dashes.slice(0, 300), shape: (await shapes(page))[0] }
    },
    'C08-12': async (page, L) => {
      // VML 椭圆：选中后形状填充下拉选标准绿色。
      const s0 = (await shapes(page))[0]
      await page.mouse.click(s0.x, s0.y); await page.waitForTimeout(800)
      await dropdown(page, '形状填充'); await swatch(page, '#00b050')
      await page.mouse.click(250, 700); await page.waitForTimeout(600)
      return await page.evaluate(() => [...document.querySelectorAll('[class*=DocumentShapeBlock_svg] [fill]')].filter(e => e.getBoundingClientRect().top > 180 && e.getBoundingClientRect().top < 950).map(e => e.getAttribute('fill')).slice(0, 6).join(' '))
    },
  }

  return { file, ops }
})())

/** Operations for C10. */
FILES.push((() => {
  // C10 域与引用：常用探针的界面操作。
  const file = 'C10-域与引用.docx'

  /**
   * Switch the ribbon to a tab.
   * @param {any} page Page.
   * @param {string} name Tab name.
   * @returns {Promise<void>}
   */
  async function tab(page, name) {
    await page.locator('button,[role=tab]').filter({ hasText: new RegExp('^' + name + '$') }).filter({ visible: true }).first().click(); await page.waitForTimeout(900)
  }

  /**
   * Texts of the table-of-contents entries shown under the 目录 title.
   * @param {any} page Page.
   * @returns {Promise<string[]>} Entry texts.
   */
  const tocEntries = page => page.evaluate(() => {
    const ps = [...document.querySelectorAll('.ProseMirror p')].filter(e => e.offsetParent)
    const i = ps.findIndex(p => p.textContent.trim() === '目录')
    const out = []
    for (const p of ps.slice(i + 1)) { const t = p.textContent.trim(); if (t.startsWith('目录由')) break; if (t) out.push(t.replace(/\s+/g, ' ').replace(/\.{3,}/g, '…')) }
    return out
  })

  const ops = {
    'C10-01': async (page, L) => {
      const before = await tocEntries(page)
      if (!await L.clickText(page, '更新目录后应出现新条目。', 12)) throw new Error('no anchor')
      await page.keyboard.press('Enter'); await page.keyboard.type('新增小节'); await page.waitForTimeout(400)
      await L.btn(page, '样式'); await page.waitForTimeout(800)
      await L.btn(page, '样式窗格'); await page.waitForTimeout(1200)
      await page.getByText('在文档中', { exact: true }).filter({ visible: true }).last().click(); await page.waitForTimeout(800)
      await page.locator('button[title=应用]', { hasText: /^heading 2/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(1200)
      await L.btn(page, '关闭').catch(() => {})
      const heading = await page.evaluate(() => { const n = getSelection().anchorNode; const p = (n?.nodeType === 3 ? n.parentElement : n)?.closest('p,h1,h2,h3'); return p ? p.tagName + ':' + p.textContent : '' })
      await L.clickText(page, '目的', 1)
      await tab(page, '引用')
      await L.btn(page, '更新目录'); await page.waitForTimeout(1200)
      await page.screenshot({ path: L.OUT + 'c1001-dlg.png' })
      const dialog = await L.dialogControls(page)
      // 对话框的两个单选为“只更新页码”与“更新整个目录”。
      const whole = page.locator('input[type=radio][value=entireTable]').filter({ visible: true }).first()
      if (await whole.count()) { await whole.check(); await L.dlgBtn(page, '确定'); await page.waitForTimeout(1500) }
      await L.gotoProbe(page, 'C10-01')
      return { before, heading, dialog: dialog.slice(0, 400), after: await tocEntries(page) }
    },
    'C10-04': async (page, L) => {
      // 1. 修改外部超链接地址：光标放进链接，插入 → 插入链接打开编辑对话框，改“地址”框。
      await L.clickText(page, 'https://example.com/', 6)
      await tab(page, '插入')
      await L.btn(page, '插入链接'); await page.waitForTimeout(1000)
      // 对话框里第一个输入框是“要显示的文字”，最后一个是“地址”。
      const address = page.locator('input[type=text]').filter({ visible: true }).last()
      await address.fill('https://example.net/changed'); await page.waitForTimeout(300)
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1000)
      const link = await page.evaluate(() => [...document.querySelectorAll('.ProseMirror a')].filter(a => a.offsetParent).map(a => a.textContent + '→' + a.getAttribute('href')).slice(0, 6).join(' | '))
      // 2. 选中一段正文，插入 → 书签 → 插入书签，命名为“新书签”。
      if (!await L.selectText(page, '超链接与书签需要在导出后保持可点击')) throw new Error('select failed')
      await tab(page, '插入')
      await L.btn(page, '书签'); await page.waitForTimeout(600)
      await page.getByRole('menuitem').filter({ hasText: '插入书签' }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      await page.screenshot({ path: L.OUT + 'c1004-bm.png' })
      const bmDialog = await L.dialogControls(page)
      // 书签名输入框打开时已获得焦点。
      await page.keyboard.type('新书签'); await page.waitForTimeout(300)
      await page.locator('button').filter({ hasText: /^添加$/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      // 3. 选中“外部超链接”几个字，插入链接 → 本文档中的位置 → 新书签。
      if (!await L.selectText(page, '外部超链接')) throw new Error('select label failed')
      await tab(page, '插入')
      await L.btn(page, '插入链接'); await page.waitForTimeout(1000)
      await page.locator('button').filter({ hasText: /^本文档中的位置$/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(800)
      await page.screenshot({ path: L.OUT + 'c1004-place.png' })
      const placeDialog = await L.dialogControls(page)
      const target = page.getByText('新书签', { exact: true }).filter({ visible: true }).first()
      await target.click(); await page.waitForTimeout(400)
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1000)
      const link2 = await page.evaluate(() => [...document.querySelectorAll('.ProseMirror a')].filter(a => a.offsetParent).map(a => a.textContent + '→' + a.getAttribute('href')).slice(0, 8).join(' | '))
      return { link, bmDialog: bmDialog.slice(0, 600), placeDialog: placeDialog.slice(0, 900), link2 }
    },
    'C10-02': async (page, L) => {
      // 在“人员安排”表格里，引用 → 插入题注：标签选“表”、位置在所选项目上方、包含章节号，题注文字“新增表”；之后的表题注应顺延。
      const caps = () => page.evaluate(() => [...document.querySelectorAll('.ProseMirror p')].map(p => p.textContent.trim()).filter(t => /^表\s?\d/.test(t)).join(' / '))
      const before = await caps()
      if (!await L.clickText(page, '岗位', 1)) throw new Error('no table')
      await tab(page, '引用')
      await L.btn(page, '插入题注'); await page.waitForTimeout(900)
      await page.getByLabel('题注类型').filter({ visible: true }).first().selectOption({ label: '表' }); await page.waitForTimeout(300)
      await page.getByLabel('位置').filter({ visible: true }).first().selectOption({ label: '所选项目上方' }).catch(() => {})
      const text = page.getByLabel('题注文字').filter({ visible: true }).first()
      const preview = await text.inputValue()
      await text.fill('新增表')
      const dialog = await L.dialogControls(page)
      await page.screenshot({ path: L.OUT + 'c1002-dlg.png' })
      await L.dlgBtn(page, '确定'); await page.waitForTimeout(1500)
      return { before, preview, dialog: dialog.split('\n').filter(l => /checkbox/.test(l)).join(' / '), after: await caps() }
    },
    'C10-03': async (page, L) => {
      // 在探针末尾新起一段，引用 → 插入交叉引用：引用类型“标题”、引用内容“标题文字”，选“范围”；再把标题“范围”改为“范围调整”，观察引用是否随之更新。
      const refs = () => page.evaluate(() => [...document.querySelectorAll('.ProseMirror p')].map(p => p.textContent.trim()).filter(t => /^(引用标题文字|新增引用)/.test(t)).join(' / '))
      if (!await L.clickText(page, '跳转到被引用位置。', 9)) throw new Error('no last paragraph')
      await page.keyboard.press('End'); await page.keyboard.press('Enter'); await page.keyboard.type('新增引用：'); await page.waitForTimeout(400)
      await tab(page, '引用')
      await L.btn(page, '插入交叉引用'); await page.waitForTimeout(900)
      const selects = page.locator('select').filter({ visible: true })
      await selects.nth(0).selectOption({ label: '标题' }); await page.waitForTimeout(400)
      await selects.nth(1).selectOption({ label: '标题文字' }); await page.waitForTimeout(400)
      await page.locator('button').filter({ hasText: /^范围$/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(400)
      await page.screenshot({ path: L.OUT + 'c1003-dlg.png' })
      await L.dlgBtn(page, '插入'); await page.waitForTimeout(1200)
      // 插入后对话框仍保持打开，关闭后再编辑正文。
      if (await page.getByRole('button', { name: '插入', exact: true }).filter({ visible: true }).count()) { await L.dlgBtn(page, '取消').catch(() => page.keyboard.press('Escape')); await page.waitForTimeout(600) }
      const inserted = await refs()
      // 标题“1.2 范围”位于探针前文，按文字位置点到“范围”之后输入。
      const h = await page.evaluate(() => {
        const e = [...document.querySelectorAll('.ProseMirror p,.ProseMirror h1,.ProseMirror h2,.ProseMirror h3')].find(x => /^(1\.2\s*)?范围$/.test(x.textContent.trim()))
        if (!e) return null
        e.scrollIntoView({ block: 'center' })
        const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode()) && !n.data.includes('范围'));
        const g = document.createRange(); const i = n.data.indexOf('范围'); g.setStart(n, i + 1); g.setEnd(n, i + 2); const b = g.getBoundingClientRect()
        return { x: b.right - 1, y: b.top + b.height / 2 }
      })
      if (!h) throw new Error('no heading')
      await page.waitForTimeout(600)
      await page.mouse.click(h.x, h.y); await page.keyboard.type('调整'); await page.waitForTimeout(1500)
      const edited = await refs()
      // 再全选后按 F9 更新域。
      await page.keyboard.press('ControlOrMeta+A'); await page.keyboard.press('F9'); await page.waitForTimeout(1500)
      await page.mouse.click(250, 700); await page.waitForTimeout(400)
      await L.gotoProbe(page, 'C10-03')
      return { inserted, edited, updated: await refs() }
    },
  }

  return { file, ops }
})())

/** Operations for C11. */
FILES.push((() => {
  // C11 脚注与尾注：常用探针的界面操作。
  const file = 'C11-脚注与尾注.docx'

  /**
   * Switch the ribbon to a tab.
   * @param {any} page Page.
   * @param {string} name Tab name.
   * @returns {Promise<void>}
   */
  async function tab(page, name) {
    await page.locator('button,[role=tab]').filter({ hasText: new RegExp('^' + name + '$') }).filter({ visible: true }).first().click(); await page.waitForTimeout(900)
  }

  /**
   * Footnote reference marks shown in the body, in order.
   * @param {any} page Page.
   * @returns {Promise<string>} Marks joined by spaces.
   */
  const refs = page => page.evaluate(() => [...document.querySelectorAll('.ProseMirror sup, .ProseMirror [class*=footnote]')].filter(e => e.offsetParent).map(e => e.textContent.trim()).filter(Boolean).slice(0, 12).join(' '))

  const ops = {
    'C11-01': async (page, L) => {
      const before = await refs(page)
      // 先切到引用选项卡，再把光标点在“第二处引用”后面，最后点插入脚注。
      await tab(page, '引用')
      if (!await L.selectText(page, '第二处引用')) throw new Error('no anchor')
      await page.keyboard.press('ArrowRight'); await page.waitForTimeout(300)
      const caret = await page.evaluate(() => { const s = getSelection(); const n = s.anchorNode; return (n?.nodeType === 3 ? n.data : n?.textContent || '').slice(0, 30) + '@' + s.anchorOffset })
      await L.btn(page, '插入脚注'); await page.waitForTimeout(1200)
      await page.keyboard.type('新增脚注。'); await page.waitForTimeout(600)
      await page.screenshot({ path: L.OUT + 'c1101-a.png' })
      const added = await refs(page)
      await L.clickText(page, '第一页的第一处引用', 2)
      await tab(page, '引用')
      await L.btn(page, '脚注和尾注设置'); await page.waitForTimeout(1000)
      await page.screenshot({ path: L.OUT + 'c1101-dlg.png' })
      // 对话框依次为：位置类型、位置、编号格式、起始编号、编号方式、应用范围。
      const selects = page.locator('select').filter({ visible: true })
      const fmtWas = await selects.nth(2).evaluate(e => e.options[e.selectedIndex].text)
      const modeWas = await selects.nth(3).evaluate(e => e.options[e.selectedIndex].text)
      await selects.nth(2).selectOption({ label: 'a、b、c、…' })
      await selects.nth(3).selectOption({ label: '每页重新编号' })
      await page.screenshot({ path: L.OUT + 'c1101-dlg2.png' })
      await L.dlgBtn(page, '应用'); await page.waitForTimeout(1500)
      await L.gotoProbe(page, 'C11-01')
      return { caret, before, added, fmtWas, modeWas, after: await refs(page) }
    },
    'C11-02': async (page, L) => {
      // 跨页长脚注：在页底脚注区单击“很长的”之后，输入“（已改）”。
      const at = await page.evaluate(() => {
        const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n
        while ((n = w.nextNode())) if (n.data.includes('这是一条很长的脚注') && n.parentElement.offsetParent) break
        if (!n) return null
        n.parentElement.scrollIntoView({ block: 'center' })
        return true
      })
      if (!at) throw new Error('no long footnote')
      await page.waitForTimeout(800)
      const r = await page.evaluate(() => {
        const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n
        while ((n = w.nextNode())) if (n.data.includes('这是一条很长的脚注') && n.parentElement.offsetParent) break
        const g = document.createRange(); const i = n.data.indexOf('很长的') + 2; g.setStart(n, i); g.setEnd(n, i + 1); const b = g.getBoundingClientRect()
        return { x: b.right - 1, y: b.top + b.height / 2, cls: n.parentElement.closest('[class*=note],[class*=Note]')?.className?.toString().slice(0, 60) || '' }
      })
      await page.mouse.click(r.x, r.y); await page.waitForTimeout(600)
      await page.keyboard.type('（已改）'); await page.waitForTimeout(1000)
      const after = await page.evaluate(() => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) if (n.data.includes('这是一条很长')) return n.data.slice(0, 30); return '' })
      await page.screenshot({ path: L.OUT + 'c1102-a.png' })
      return { area: r.cls, after }
    },
    'C11-03': async (page, L) => {
      // 在“第二处尾注引用”之后插入尾注并输入文字；再在脚注和尾注设置里把尾注位置改为“文档结尾”（样本原为节末，用来确认位置可改）。
      await tab(page, '引用')
      if (!await L.selectText(page, '第二处尾注引用')) throw new Error('no anchor')
      await page.keyboard.press('ArrowRight'); await page.waitForTimeout(300)
      await L.btn(page, '插入尾注'); await page.waitForTimeout(1200)
      await page.keyboard.type('新增尾注。'); await page.waitForTimeout(800)
      await page.screenshot({ path: L.OUT + 'c1103-a.png' })
      await L.gotoProbe(page, 'C11-03')
      await L.clickText(page, '本节到此结束', 2)
      await tab(page, '引用')
      await L.btn(page, '脚注和尾注设置'); await page.waitForTimeout(1000)
      const selects = page.locator('select').filter({ visible: true })
      const options = await selects.evaluateAll(es => es.map(e => [...e.options].map(o => (o.selected ? '*' : '') + o.text).join('/')).join(' || '))
      await selects.nth(0).selectOption({ label: '尾注' }); await page.waitForTimeout(400)
      const pos = await selects.nth(1).evaluate(e => [...e.options].map(o => (o.selected ? '*' : '') + o.text).join('/'))
      await selects.nth(1).selectOption({ label: '文档结尾' }); await page.waitForTimeout(300)
      await page.screenshot({ path: L.OUT + 'c1103-dlg.png' })
      await L.dlgBtn(page, '应用'); await page.waitForTimeout(1500)
      return { options: options.slice(0, 300), pos }
    },
  }

  return { file, ops }
})())

/** Operations for C12. */
FILES.push((() => {
  // C12 审阅：常用探针的界面操作。
  const file = 'C12-审阅.docx'

  /**
   * Switch the ribbon to a tab and confirm it is active.
   * @param {any} page Page.
   * @param {string} name Tab name.
   * @returns {Promise<void>}
   */
  async function tab(page, name) {
    await page.locator('button,[role=tab]').filter({ hasText: new RegExp('^' + name + '$') }).filter({ visible: true }).first().click(); await page.waitForTimeout(900)
  }

  /**
   * Tracked insertions and deletions rendered in the paragraph that holds a text.
   * @param {any} page Page.
   * @param {string} text Paragraph text fragment.
   * @returns {Promise<string>} Paragraph markup summary.
   */
  const marks = (page, text) => page.evaluate(text => {
    const p = [...document.querySelectorAll('.ProseMirror p')].find(e => e.offsetParent && e.textContent.includes(text))
    if (!p) return ''
    return [...p.querySelectorAll('*')].filter(e => /ins|del|insert|delet/i.test(e.tagName + ' ' + e.className)).map(e => e.tagName + '.' + e.className.toString().slice(0, 30) + ':' + e.textContent).join(' | ')
  }, text)

  /**
   * Visible controls whose label mentions a keyword, for locating comment actions.
   * @param {any} page Page.
   * @param {RegExp} re Keyword pattern.
   * @returns {Promise<string>} Labels with positions.
   */
  const controls = (page, re) => page.evaluate(src => {
    const re = new RegExp(src)
    return [...document.querySelectorAll('button,textarea,input,[contenteditable=true],[role=button],[role=menuitem]')].filter(e => e.offsetParent && !e.closest('.ProseMirror')).map(e => { const b = e.getBoundingClientRect(); return (e.getAttribute('aria-label') || e.getAttribute('placeholder') || e.innerText || e.tagName).trim().replace(/\s+/g, ' ').slice(0, 30) + '@' + Math.round(b.left) + ',' + Math.round(b.top) }).filter(t => re.test(t)).join(' | ')
  }, re.source)

  const ops = {
    'C12-01': async (page, L) => {
      const before = await marks(page, '会议定于')
      await tab(page, '审阅')
      await L.clickText(page, '周四', 1)
      await L.btn(page, '接受当前更改')
      await page.waitForTimeout(800)
      await L.clickText(page, '两天', 1)
      await L.btn(page, '拒绝当前更改')
      await page.waitForTimeout(800)
      return { before, after: await marks(page, '会议定于'), text: await page.evaluate(() => [...document.querySelectorAll('.ProseMirror p')].find(e => e.offsetParent && e.textContent.includes('会议定于'))?.textContent) }
    },
    'C12-05': async (page, L) => {
      await L.clickText(page, '本季度销售额', 2)
      await page.waitForTimeout(1200)
      await tab(page, '审阅')
      // 功能区“批注”按钮打开批注窗格。
      await page.locator('button').filter({ hasText: /^批注$/ }).filter({ visible: true }).nth(1).click(); await page.waitForTimeout(1500)
      const box = page.getByPlaceholder(/^回复/).filter({ visible: true }).first()
      await box.click(); await page.keyboard.type('已核对，数据无误。'); await page.waitForTimeout(400)
      await page.getByRole('button', { name: '回复', exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(1500)
      await page.screenshot({ path: L.OUT + 'c1205-a.png' })
      // 光标仍在第一条批注的范围内，用功能区“解决”把它标为已解决。
      await L.clickText(page, '本季度销售额', 2)
      await page.locator('button').filter({ hasText: /^解决$/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(1500)
      await page.screenshot({ path: L.OUT + 'c1205-b.png' })
      const panel = await page.evaluate(() => { const c = [...document.querySelectorAll('div')].filter(e => e.offsetParent && e.getBoundingClientRect().left > 1220 && e.getBoundingClientRect().width > 250 && e.innerText.includes('审阅者甲')); const e = c[c.length - 1]; return e ? e.innerText.replace(/\s+/g, ' ').slice(0, 200) : '' })
      return { panel }
    },
    'C12-02': async (page, L) => {
      // 光标放进“改为加粗”的那几个字，审阅 → 接受当前更改，只接受这一处格式修订。
      await tab(page, '审阅')
      if (!await L.clickText(page, '这几个字', 2, 0)) throw new Error('no revision')
      await L.btn(page, '接受当前更改'); await page.waitForTimeout(1000)
      await page.screenshot({ path: L.OUT + 'c1202-a.png' })
      return await page.evaluate(() => { const p = [...document.querySelectorAll('.ProseMirror p')].find(e => e.offsetParent && e.textContent.includes('字符格式修订')); return p ? [...p.querySelectorAll('[class*=format], [data-format-change], [class*=Format]')].map(e => e.className.toString().slice(0, 40) + ':' + e.textContent).join(' | ') : '' })
    },
    'C12-06': async (page, L) => {
      // 审阅 → 显示标记 → 特定审阅者：先取消“所有审阅者”，再只勾选“审阅者甲”；然后用“接受”下拉里的“接受所有显示的更改”。
      const menu = () => page.evaluate(() => [...document.querySelectorAll('[role^=menuitem]')].filter(e => e.offsetParent).map(e => (e.getAttribute('aria-label') || e.innerText).trim().replace(/\s+/g, ' ') + (e.getAttribute('aria-checked') === 'true' ? '✓' : '')).join('|'))
      const people = async who => {
        await tab(page, '审阅')
        await L.btn(page, '显示标记'); await page.waitForTimeout(600)
        await page.locator('[role^=menuitem]').filter({ hasText: /特定审阅者/ }).filter({ visible: true }).first().hover(); await page.waitForTimeout(700)
        await page.locator('[role^=menuitem]').filter({ hasText: new RegExp('^' + who + '$') }).filter({ visible: true }).first().click(); await page.waitForTimeout(700)
        const m = await menu()
        await page.keyboard.press('Escape'); await page.keyboard.press('Escape'); await page.waitForTimeout(400)
        return m
      }
      const before = await marks(page, '项目第一阶段')
      await people('所有审阅者')
      const shown = await people('审阅者甲')
      await L.clickText(page, '项目', 0, 0)
      await tab(page, '审阅')
      const acc = page.locator('button[aria-haspopup], button[aria-expanded]').filter({ hasText: /^接受/ }).filter({ visible: true })
      const arrow = (await acc.count()) ? acc.first() : page.getByRole('button', { name: '接受当前更改', exact: true }).filter({ visible: true }).nth(1)
      await arrow.click(); await page.waitForTimeout(700)
      const items = await menu()
      await page.screenshot({ path: L.OUT + 'c1206-menu.png' })
      await page.locator('[role^=menuitem]').filter({ hasText: /所有显示的(修订|更改)/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(1200)
      await people('所有审阅者')
      return { before, shown, items, after: await marks(page, '项目第一阶段') }
    },
  }

  return { file, ops }
})())

/** Operations for C13. */
FILES.push((() => {
  // C13 公式：双击公式进入可视公式编辑器（math-field），用键盘与鼠标在编辑器里修改，点页面外空白处提交。
  const file = 'C13-公式.docx'

  /**
   * Centre of the rendered formula whose LaTeX source contains a fragment.
   * @param {any} page Page.
   * @param {string} frag LaTeX fragment.
   * @returns {Promise<{x:number,y:number}|null>} Centre in the viewport.
   */
  const mathAt = (page, frag) => page.evaluate(frag => {
    const a = [...document.querySelectorAll('annotation')].find(a => a.textContent.includes(frag) && a.closest('[title=双击编辑]')?.offsetParent)
    if (!a) return null
    const b = a.closest('[title=双击编辑]').getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2 }
  }, frag)

  /**
   * LaTeX source of the rendered formula that contains a fragment, read back after editing.
   * @param {any} page Page.
   * @param {string} frag LaTeX fragment.
   * @returns {Promise<string>} Source or empty.
   */
  const source = (page, frag) => page.evaluate(frag => [...document.querySelectorAll('annotation')].find(a => a.textContent.includes(frag))?.textContent ?? '', frag)

  /**
   * Double-click a formula to open the visual formula editor.
   * @param {any} page Page.
   * @param {string} frag LaTeX fragment of the formula.
   * @returns {Promise<string>} Editor value.
   */
  async function open(page, frag) {
    const c = await mathAt(page, frag)
    if (!c) throw new Error('no formula ' + frag)
    await page.mouse.dblclick(c.x, c.y); await page.waitForTimeout(1500)
    return page.evaluate(() => document.activeElement.tagName === 'MATH-FIELD' ? document.activeElement.value : '')
  }

  /**
   * Current value of the formula editor.
   * @param {any} page Page.
   * @returns {Promise<string>} Value.
   */
  const value = page => page.evaluate(() => document.querySelector('math-field')?.value ?? '')

  /**
   * Click just right of a glyph inside the formula editor, placing the caret after it.
   * @param {any} page Page.
   * @param {string|null} text Glyph text, or null for any glyph.
   * @param {number|string} [pick] Occurrence index; 'top' (highest), 'left-top' (higher of the two leftmost), 'bottom-left'/'bottom-right' (lowest row), or 'slotN' (Nth empty slot).
   * @returns {Promise<string>} Text of the clicked glyph.
   */
  async function after(page, text, pick = 0) {
    const r = await page.evaluate(([text, pick]) => {
      const root = document.querySelector('math-field')?.shadowRoot
      const all = [...(root?.querySelectorAll('.ML__content span') ?? [])].filter(s => s.childElementCount === 0 && s.textContent.trim() && (text === null || s.textContent === text) && s.getBoundingClientRect().width > 0)
        .map(s => ({ s, b: s.getBoundingClientRect() }))
      let hit
      if (typeof pick === 'string' && pick.startsWith('slot')) {
        // Cells of a newly added row hold no glyph: take the last row box of the Nth table column.
        const col = [...(root?.querySelectorAll('.ML__mtable > [class^=col-align]') ?? [])][Number(pick.slice(4))]
        const rows = col ? [...col.querySelectorAll('.ML__vlist > span')] : []
        const box = rows[rows.length - 1]?.lastElementChild
        if (box) { const b = box.getBoundingClientRect(); return { x: b.left + 1, y: b.top + b.height / 2, t: 'empty cell' } }
      } else if (pick === 'left-top') hit = all.sort((a, b) => a.b.left - b.b.left).slice(0, 2).sort((a, b) => a.b.top - b.b.top)[0]
      else if (pick === 'top') hit = all.sort((a, b) => a.b.top - b.b.top)[0]
      else if (typeof pick === 'string') {
        const low = Math.max(...all.map(a => a.b.top)); const row = all.filter(a => a.b.top > low - 4).sort((a, b) => a.b.left - b.b.left)
        hit = pick === 'bottom-left' ? row[0] : row[row.length - 1]
      } else hit = all[pick]
      if (!hit) return null
      return { x: hit.b.right - 1, y: hit.b.top + hit.b.height / 2, t: hit.s.textContent || hit.s.className }
    }, [text, pick])
    if (!r) throw new Error('no glyph ' + text)
    await page.mouse.click(r.x, r.y); await page.waitForTimeout(400)
    return r.t
  }

  /**
   * Leave the formula editor by clicking the grey area beside the page.
   * @param {any} page Page.
   * @returns {Promise<void>}
   */
  async function commit(page) { await page.mouse.click(250, 700); await page.waitForTimeout(1200) }

  const ops = {
    'C13-01': async (page, L) => {
      const before = await open(page, 'E=m')
      // E = m c² ：把 m 改成大写 M。
      await after(page, 'm'); await page.keyboard.press('Backspace'); await page.keyboard.type('M'); await page.waitForTimeout(400)
      const edited = await value(page)
      await commit(page)
      return { before, edited, after: await source(page, 'E=') }
    },
    'C13-02': async (page, L) => {
      const before = await open(page, 'a}^{2}')
      // a² + b² = c² 末尾追加 “+d”。
      await page.keyboard.press('End'); await page.keyboard.type('+d'); await page.waitForTimeout(400)
      const edited = await value(page)
      await commit(page)
      // 公式编号 (1) 是正文文字，直接改成 (3)。
      if (!await L.selectText(page, '(1)', 0, 1, 1)) throw new Error('no number')
      await page.keyboard.type('3'); await page.waitForTimeout(400)
      return { before, edited, after: await source(page, '+d'), number: await page.evaluate(() => [...document.querySelectorAll('.ProseMirror p')].filter(p => p.offsetParent && /\(\d\)/.test(p.textContent)).map(p => p.textContent.trim().slice(-6)).join(' ')) }
    },
    'C13-03': async (page, L) => {
      const before = await open(page, 'x+1')
      // 分子 x+1 改为 x+2。
      await after(page, '1', 'left-top'); await page.keyboard.press('Backspace'); await page.keyboard.type('2'); await page.waitForTimeout(400)
      const frac = await value(page)
      await commit(page)
      // 根式 √(x+y)：选中整个根式，用 公式 → 结构 → 根式 → n 次根 套上带次数的根号，再在次数格里输入 3。
      const before2 = await open(page, 'x+y')
      await page.keyboard.press('Home'); await page.keyboard.press('Shift+ArrowRight'); await page.waitForTimeout(300)
      await page.getByRole('button', { name: '结构' }).filter({ visible: true }).first().click(); await page.waitForTimeout(700)
      await page.getByRole('button', { name: /^根式/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(700)
      await page.getByText('n 次根', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(800)
      const inserted = await value(page)
      // 模板替换了选中的根式而不是套在外面，只能在两个空位里重新输入次数与被开方式。
      await page.keyboard.type('3'); await page.keyboard.press('Tab'); await page.keyboard.type('x+y'); await page.waitForTimeout(400)
      const rebuilt = await value(page)
      await page.screenshot({ path: L.OUT + 'c1303-root.png' })
      await commit(page)
      return { before, frac, before2, inserted, rebuilt, after: await source(page, 'x+y') }
    },
    'C13-04': async (page, L) => {
      const before = await open(page, 'matrix')
      // 矩阵第一行第三个元素 2 改为 5。
      await after(page, '2'); await page.keyboard.press('Backspace'); await page.keyboard.type('5'); await page.waitForTimeout(400)
      const matrix = await value(page)
      await commit(page)
      // 分段函数：光标放在第二行末尾按 Ctrl+Enter 添加一行，编辑器随即提交；重新双击后在新行的两个空位里输入内容。
      const before2 = await open(page, 'cases')
      await after(page, '0', 1)
      await page.keyboard.press('Control+Enter'); await page.waitForTimeout(1000)
      const added = await source(page, 'cases')
      const stayed = await page.evaluate(() => document.activeElement.tagName === 'MATH-FIELD')
      if (!stayed) await open(page, 'cases')
      const slot2 = await after(page, null, 'slot1'); await page.keyboard.type('x=0'); await page.waitForTimeout(400)
      const slot1 = await after(page, null, 'slot0'); await page.keyboard.type('0,'); await page.waitForTimeout(400)
      const cases = await value(page)
      await page.screenshot({ path: L.OUT + 'c1304-cases.png' })
      await commit(page)
      const tried = { added, stayed, slot1, slot2 }
      return { before, matrix, before2, tried, cases, after: await source(page, 'cases') }
    },
    'C13-05': async (page, L) => {
      const before = await open(page, '\\int')
      // 积分上限 1 改为 2、下限 0 改为 1。
      await after(page, '1'); await page.keyboard.press('Backspace'); await page.keyboard.type('2'); await page.waitForTimeout(300)
      await after(page, '0'); await page.keyboard.press('Backspace'); await page.keyboard.type('1'); await page.waitForTimeout(300)
      const edited = await value(page)
      await commit(page)
      return { before, edited, after: await source(page, '\\int') }
    },
    'C13-06': async (page, L) => {
      const end = await L.findText(page, '的图片。'); await page.waitForTimeout(800)
      const img = await page.evaluate(() => { const p = [...document.querySelectorAll('.ProseMirror p')].find(e => e.offsetParent && e.textContent.includes('旧式公式对象：')); const i = p?.querySelector('img'); if (!i) return null; const b = i.getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2, w: b.width, l: b.left } })
      if (!img) throw new Error('no object')
      await page.mouse.click(img.x, img.y); await page.waitForTimeout(700)
      const selectedKind = await page.evaluate(() => { const s = document.querySelector('.ProseMirror-selectednode, [class*=selected] img, [class*=image-handle]'); return s ? s.tagName + '.' + String(s.className).slice(0, 60) : 'none:' + getSelection().toString() })
      await page.mouse.dblclick(img.x, img.y); await page.waitForTimeout(1200)
      await page.screenshot({ path: L.OUT + 'c1306-dbl.png' })
      const dialog = await L.dialogControls(page)
      await page.keyboard.press('Escape'); await page.waitForTimeout(300)
      await page.mouse.click(img.x, img.y, { button: 'right' }); await page.waitForTimeout(800)
      const menu = await page.evaluate(() => [...document.querySelectorAll('[role=menuitem]')].filter(e => e.offsetParent).map(e => e.innerText.trim().split('\n')[0]).join('|'))
      await page.keyboard.press('Escape'); await page.waitForTimeout(300)
      // 移动：选中对象后拖到本段句末“图片。”之后。
      await page.mouse.click(img.x, img.y); await page.waitForTimeout(800)
      await page.screenshot({ path: L.OUT + 'c1306-sel.png' })
      // Selecting the picture can scroll the page, so measure the picture and the drop point again.
      const at = await page.evaluate(() => {
        const p = [...document.querySelectorAll('.ProseMirror p')].find(e => e.offsetParent && e.textContent.includes('旧式公式对象：'))
        const b = p.querySelector('img').getBoundingClientRect()
        const w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); let n, t
        while ((n = w.nextNode())) if (n.data.includes('的图片。')) t = n
        const r = document.createRange(); const i = t.data.indexOf('的图片。') + 4; r.setStart(t, i - 1); r.setEnd(t, i); const e = r.getBoundingClientRect()
        return { x: b.left + b.width / 2, y: b.top + b.height / 2, ex: e.right + 1, ey: e.top + e.height / 2 }
      })
      img.x = at.x; img.y = at.y; end.x = at.ex - 1; end.width = 0; end.y = at.ey; end.height = 0
      await page.mouse.move(img.x, img.y); await page.mouse.down()
      await page.mouse.move((img.x + end.x + end.width) / 2, end.y + end.height / 2, { steps: 8 }); await page.mouse.move(end.x + end.width + 1, end.y + end.height / 2, { steps: 8 }); await page.mouse.up()
      await page.waitForTimeout(1200)
      const order = await page.evaluate(() => { const p = [...document.querySelectorAll('.ProseMirror p')].find(e => e.offsetParent && e.textContent.includes('旧式公式对象：')); return [...p.childNodes].map(n => n.nodeName === 'IMG' || n.querySelector?.('img') ? '[IMG]' : n.textContent).join('').slice(0, 80) })
      return { selectedKind, dialog: dialog.slice(0, 200), menu, order }
    },
  }

  return { file, ops }
})())

/** Operations for C09. */
FILES.push((() => {
  // C09 图表：选中图表后用 图表设计 → 编辑数据、添加图表元素，以及 格式 → 格式窗格 修改。
  const file = 'C09-图表.docx'

  /**
   * Select the first chart visible near the current probe.
   * @param {any} page Page.
   * @returns {Promise<void>}
   */
  async function selectChart(page) {
    const c = await page.evaluate(() => [...document.querySelectorAll('.chart-block-wrapper')].map(e => e.getBoundingClientRect()).find(b => b.top > 180 && b.top < 950))
    if (!c) throw new Error('no chart')
    await page.mouse.click(c.left + c.width / 2, c.top + c.height / 2); await page.waitForTimeout(700)
  }

  /**
   * Switch to a chart ribbon tab.
   * @param {any} page Page.
   * @param {string} name Tab name.
   * @returns {Promise<void>}
   */
  const tab = async (page, name) => { await page.locator('button,[role=tab]').filter({ hasText: new RegExp('^' + name + '$') }).filter({ visible: true }).first().click(); await page.waitForTimeout(600) }

  /**
   * Open 编辑数据, fill cells by their accessible names and an optional title, then press 完成.
   * @param {any} page Page.
   * @param {Record<string,string>} cells Cell label to value.
   * @param {string} [title] New chart title.
   * @returns {Promise<string>} Title before editing.
   */
  async function editData(page, cells, title) {
    await tab(page, '图表设计')
    await page.getByRole('button', { name: '编辑数据', exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(1500)
    const t = page.locator('input').filter({ visible: true }).nth(1)
    const was = await t.inputValue()
    if (title) await t.fill(title)
    for (const [label, v] of Object.entries(cells)) await page.getByLabel(label, { exact: true }).filter({ visible: true }).first().fill(v)
    await page.screenshot({ path: OUT + 'c09-data.png' })
    await page.getByRole('button', { name: '完成', exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(1500)
    return was
  }

  /**
   * Visible chart texts near the current probe.
   * @param {any} page Page.
   * @returns {Promise<string>} Texts of the first visible chart.
   */
  const texts = page => page.evaluate(() => { const e = [...document.querySelectorAll('.chart-block-wrapper')].find(x => { const b = x.getBoundingClientRect(); return b.top > 180 && b.top < 950 }); return e ? [...e.querySelectorAll('text')].map(t => t.textContent).join(' ') : '' })

  const ops = {
    'C09-01': async (page, L) => {
      // 簇状柱形图：编辑数据把华东第一季度 120 改为 200，并在同一对话框把标题改为“各地区季度销售额（已改）”。
      await selectChart(page)
      const was = await editData(page, { '系列 1, 类别 1': '200' }, '各地区季度销售额（已改）')
      await L.gotoProbe(page, 'C09-01')
      return { was, after: (await texts(page)).slice(0, 200) }
    },
    'C09-02': async (page, L) => {
      // 折线图：格式 → 当前所选内容选“访问量”系列，格式窗格 → 填充与线条把线条改为红色、数据标记改为菱形。
      await selectChart(page)
      await tab(page, '格式')
      await page.getByRole('button', { name: '格式窗格', exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      const element = page.locator('select').filter({ has: page.locator('option', { hasText: '数据系列 · 访问量' }) }).filter({ visible: true }).first()
      await element.selectOption({ label: '数据系列 · 访问量' }); await page.waitForTimeout(800)
      await page.getByText('填充与线条', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(800)
      await page.getByRole('button', { name: '颜色', exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(700)
      await page.locator('[role=gridcell][aria-label="#ff0000"], [title="#ff0000"]').filter({ visible: true }).first().click(); await page.waitForTimeout(900)
      const marker = page.locator('select').filter({ has: page.locator('option', { hasText: '星形' }) }).filter({ visible: true }).first()
      const was = await marker.inputValue()
      await marker.selectOption({ label: '菱形' }); await page.waitForTimeout(900)
      await page.screenshot({ path: OUT + 'c0902-pane.png' })
      await page.getByRole('button', { name: '关闭', exact: true }).filter({ visible: true }).first().click().catch(() => {}); await page.waitForTimeout(500)
      return { was }
    },
    'C09-03': async (page, L) => {
      // 饼图：编辑数据把第一扇区的值改为 60；添加图表元素 → 数据标签 → 数据点外侧末端。
      await selectChart(page)
      const was = await editData(page, { '系列 1, 类别 1': '60' })
      await L.gotoProbe(page, 'C09-03')
      await selectChart(page)
      await tab(page, '图表设计')
      await page.locator('button').filter({ hasText: /^添加图表元素/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(700)
      await page.locator('[role^=menuitem]').filter({ hasText: /^数据标签/ }).filter({ visible: true }).first().hover(); await page.waitForTimeout(700)
      await page.locator('[role^=menuitem]').filter({ hasText: /^数据点外侧末端$/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      return { was, after: (await texts(page)).slice(0, 200) }
    },
  }

  return { file, ops }
})())

FILES.push((() => {
  // C14 中文特殊排版：页面视图下该文件停在草稿预览不能编辑，先切到 Web 版式。
  const file = 'C14-中文特殊排版.docx'

  /**
   * Switch to Web layout once so the document becomes editable.
   * @param {any} page Page.
   * @returns {Promise<void>}
   */
  async function webLayout(page) {
    const b = page.getByRole('button', { name: 'Web 版式', exact: true }).filter({ visible: true }).first()
    if (await b.getAttribute('aria-pressed') === 'true') return
    await b.click(); await page.waitForTimeout(2500)
  }

  const ops = {
    'C14-01': async (page, L) => {
      // 单击“长”的拼音后 开始 → 拼音指南：改拼音文字与字号，点确定。
      await webLayout(page)
      await L.gotoProbe(page, 'C14-01')
      await page.locator('ruby.mrnote-ruby[title="zhǎng"]').filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      await page.getByRole('button', { name: /拼音指南/ }).filter({ visible: true }).first().click(); await page.waitForTimeout(1000)
      const rt = page.getByLabel('拼音文字 1').filter({ visible: true }).first()
      const was = await rt.inputValue()
      await rt.fill('cháng')
      const size = page.locator('input[type=number]').filter({ visible: true }).nth(1)
      const sizeWas = await size.inputValue()
      await size.fill('8'); await page.waitForTimeout(300)
      // 字号建议列表会盖住“确定”，先点对话框标题收起。
      await page.getByText('拼音指南', { exact: true }).filter({ visible: true }).last().click(); await page.waitForTimeout(400)
      await page.getByTestId('document-phonetic-guide-default-action').click(); await page.waitForTimeout(1200)
      const after = await page.evaluate(() => [...document.querySelectorAll('ruby.mrnote-ruby')].filter(e => e.offsetParent && /^长/.test(e.textContent)).map(e => e.textContent + ' rt=' + getComputedStyle(e.querySelector('rt')).fontSize).join('|'))
      return { was, sizeWas, after }
    },
  }

  return { file, ops }
})())

FILES.push((() => {
  // C15 控件与对象：内容控件的下拉、日期是产品渲染的原生 select / date 输入框。
  const file = 'C15-控件与对象.docx'

  const ops = {
    'C15-01': async (page, L) => {
      // 纯文本控件末尾输入；下拉列表选“选项三”、组合框选“北区”；日期改为 3 月 20 日；单击未选复选框。
      await L.clickText(page, '纯文本控件内容', 7)
      await page.keyboard.type('加'); await page.waitForTimeout(500)
      await page.locator('select[aria-label="下拉列表"]').filter({ visible: true }).first().selectOption({ label: '选项三' }); await page.waitForTimeout(800)
      await page.locator('select[aria-label="组合框"]').filter({ visible: true }).first().selectOption({ label: '北区' }); await page.waitForTimeout(800)
      await page.locator('input[aria-label="日期"]').filter({ visible: true }).first().fill('2026-03-20'); await page.waitForTimeout(800)
      const box = await page.evaluate(() => { const e = [...document.querySelectorAll('[data-content-control-type=checkbox][data-content-control-checked=false]')].find(x => x.offsetParent); if (!e) return null; const b = e.getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2 } })
      if (box) { await page.mouse.click(box.x, box.y); await page.waitForTimeout(800) }
      return page.evaluate(() => [...document.querySelectorAll('.ProseMirror p')].filter(p => p.offsetParent && /纯文本：|下拉列表：|组合框：|日期：|复选框：/.test(p.textContent)).map(p => p.textContent.trim() + ' [' + [...p.querySelectorAll('select,input')].map(e => e.value).join(',') + '] [' + [...p.querySelectorAll('[data-content-control-type=checkbox]')].map(e => e.getAttribute('data-content-control-checked')).join(',') + ']').join(' | '))
    },
  }

  return { file, ops }
})())

/**
 * Run every probe of one file with before/after shots, then export the edited document.
 * @param {{file: string, ops: Record<string, Function>}} mod File and its probe operations.
 * @param {string[]} only Probe ids to run; empty runs all and exports.
 * @returns {Promise<Record<string, any>>} Log of results per probe and the export status.
 */
async function runFile(mod, only) {
  const dir = RESULTS + mod.file.replace(/\.docx$/, '') + '/edit/'
  await mkdir(dir, { recursive: true })
  const log = {}
  const { browser, page } = await launch()
  try {
    await openDoc(page, DOCX + mod.file)
    for (const [id, op] of Object.entries(mod.ops)) {
      if (only.length && !only.includes(id)) continue
      const entry = { id }
      try {
        if (!await gotoProbe(page, id)) throw new Error('probe page not found')
        await page.screenshot({ path: dir + id + '-before.png' })
        entry.result = await op(page, L)
      } catch (e) { entry.error = e.message.slice(0, 300) }
      await page.keyboard.press('Escape').catch(() => {})
      // Click the grey area beside the page so the floating selection toolbar does not cover the result.
      await page.mouse.click(250, 900).catch(() => {})
      await page.waitForTimeout(500)
      await page.screenshot({ path: dir + id + '-after.png' })
      log[id] = entry
      console.log(JSON.stringify(entry))
    }
    if (!only.length) {
      exportWord.confirmed = false
      try { await exportWord(page, dir + 'export-ops.docx'); log.export = exportWord.confirmed ? 'ok (确认导出按页面重写的副本)' : 'ok' } catch (e) {
        // Keep the product's own error text (save failure, pending confirmation) next to the timeout.
        const why = await page.evaluate(() => [...document.querySelectorAll('div,span')].filter(x => x.offsetParent && x.children.length === 0 && /无法导出|失败|Invalid|Collaboration|冲突/.test(x.textContent)).map(x => x.textContent.trim()).slice(0, 4).join(' / ')).catch(() => '')
        log.export = 'failed: ' + e.message.slice(0, 80) + ' | ' + why
      }
      console.log('export', mod.file, log.export)
    }
  } finally {
    await browser.close()
  }
  await writeFile(OUT + 'log-' + mod.file.slice(0, 3) + '.json', JSON.stringify(log, null, 1))
  return log
}

/**
 * Entry point: pick files and probes from the command line and run them one after another.
 * @returns {Promise<void>}
 */
async function main() {
  const args = process.argv.slice(2)
  const probes = args.filter(a => /^C\d\d-\d\d$/.test(a))
  const prefixes = args.filter(a => /^C\d\d$/.test(a)).concat(probes.map(p => p.slice(0, 3)))
  if (!existsSync(OUT + 'replace.png')) await writeReplacementPng(OUT + 'replace.png')
  for (const mod of FILES) {
    if (prefixes.length && !prefixes.includes(mod.file.slice(0, 3))) continue
    await runFile(mod, probes.filter(p => p.startsWith(mod.file.slice(0, 3))))
  }
}

/**
 * Write the 240 × 180 magenta PNG used to replace the C08-01 picture.
 * @param {string} path Target path.
 * @returns {Promise<void>}
 */
async function writeReplacementPng(path) {
  const { deflateSync, crc32 } = await import('node:zlib')
  const w = 240, h = 180
  const raw = Buffer.alloc((w * 3 + 1) * h)
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) raw.set([200, 40, 160], y * (w * 3 + 1) + 1 + x * 3)
  const chunk = (type, data) => { const len = Buffer.alloc(4); len.writeUInt32BE(data.length); const body = Buffer.concat([Buffer.from(type), data]); const crc = Buffer.alloc(4); crc.writeUInt32BE(crc32(body) >>> 0); return Buffer.concat([len, body, crc]) }
  const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(w, 0); ihdr.writeUInt32BE(h, 4); ihdr.set([8, 2, 0, 0, 0], 8)
  await mkdir(OUT, { recursive: true })
  await writeFile(path, Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', ihdr), chunk('IDAT', deflateSync(raw)), chunk('IEND', Buffer.alloc(0))]))
}

export { L, FILES, launch, openDoc, runFile }

if (import.meta.url === pathToFileURL(process.argv[1]).href) await main()
