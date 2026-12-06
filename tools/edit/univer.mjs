// Edit-dimension test for Univer (office.univer.ai/exchange), following tools/edit/PROTOCOL.zh-CN.md.
// node tools/edit/univer.mjs <quirekit-repo> <results-date-dir> [<log-dir>] [stem...]
//   Runs the weight-3 probe operations through Univer's own toolbar, context menu, side panels and mouse, saving
//   <date>/univer/<stem>/edit/<probe>-before.png / -after.png and export-ops.docx, plus <log-dir>/<stem>.json.
// node tools/edit/univer.mjs --csv <results-date-dir>
//   Writes <date>/edit/univer.csv from the VERDICTS table below (filled in after reviewing screenshots and exports).
// Univer paints each page on one canvas, so text is addressed by page-relative CSS coordinates taken from the
// earlier render capture (<date>/univer/<stem>/pages, 1.5x). Page scripts only locate elements and read state;
// every change goes through the product UI. Only public probe files are uploaded.
import { createRequire } from 'node:module'
import { mkdir, readdir, readFile, writeFile } from 'node:fs/promises'
import { join, resolve } from 'node:path'

const PAGE_URL = 'https://office.univer.ai/exchange'
const DOCS = resolve(new URL('../../documents/probes/docx/', import.meta.url).pathname)
const GAP = 21
const SIDEBAR = 'section[aria-label="Sidebar panel"]'

/**
 * Final grades per probe: [grade, note]. Grades follow PROTOCOL.zh-CN.md.
 * @type {Record<string, [string, string]>}
 */
const VERDICTS = {
  'C01-01': ['部分', '开始选项卡字体框分别改中文与英文字体，英文改 Arial 成功，但字体列表只有系统字体、无“黑体”，输入黑体只匹配到“冬青黑体简体中文”，中文字体无法改成目标字体'],
  'C01-02': ['可编辑', '开始选项卡字号框输入数值 12、20 后显示与导出均生效（导出 sz 24/40）；字号框只收数字，不提供“小四”等中文字号名'],
  'C01-03': ['仅保留', '波浪线等下划线类型能显示并在旁边输入后保留，但开始选项卡只有下划线开关，菜单、右键与面板均无下划线线型入口，无法改线型'],
  'C01-04': ['部分', '开始选项卡删除线按钮可增删单删除线，但无双删除线入口，对双删除线文字点按钮会直接清除（导出 strike 与 dstrike 均为 0）'],
  'C01-05': ['部分', '开始选项卡上标/下标按钮把上标改为下标成功，但字符提升/降低位置既不显示也无入口'],
  'C01-07': ['部分', '开始选项卡“文本背景色”把黄色改为绿色并给文字加灰底，显示正确但导出写成 shd 底纹而非 highlight 突出显示'],
  'C02-01': ['不可用', '分散对齐被显示成两端对齐，开始选项卡只有左/中/右/两端四种对齐、无分散对齐入口，导出也丢掉了对齐值'],
  'C02-02': ['可编辑', '右键 Paragraph Settings 把首行缩进改为悬挂 28px、左缩进 56px，导出 ind left=840 hanging=420；面板对原值显示为 0'],
  'C02-03': ['可编辑', '右键 Paragraph Settings 的 Line Space 改为 Exactly 26.67px 与 Multi 2，导出为固定值 401 与 2 倍行距'],
  'C02-04': ['可编辑', '右键 Paragraph Settings 把段前改 16px、段后改 12px，导出 240/180 twips；原“段前 1 行”按行单位在面板里显示为 0'],
  'C02-09': ['不可用', '关闭孤行控制、与下段同页等分页开关的段落与默认段落显示相同，Paragraph Settings、右键与菜单均无分页控制入口'],
  'C03-01': ['仅保留', '开始选项卡 Heading 下拉只能套用 Normal/Title/Heading 1–5，菜单、右键与面板均无新建或修改样式定义的入口'],
  'C03-02': ['仅保留', '样式可显示并能套用，但没有修改样式（字体、段落、基于）的对话框，样式定义无法编辑'],
  'C03-05': ['部分', '开始选项卡“清除格式”能去掉直接格式，但同时把 Heading 1 样式一并清除并改成 Normal 直接格式，无法只清直接格式保留样式'],
  'C04-01': ['可编辑', '在“1.1 适用范围”后回车，空项按 Tab 降级后输入“新增条目”，编号自动成为 1.1.1 并把后续条目顺延为 1.1.2、1.1.3'],
  'C04-02': ['仅保留', '中文编号能显示，但开始选项卡编号下拉只有 6 个西文预设，无“第一、”格式和起始值设置，右键也无编号选项'],
  'C04-03': ['受损', '正文段落套用 Heading 2 只得到标题间距，没有编号和标题字体，且前面的“1.2 目标”被重新编成“1.1”'],
  'C04-04': ['部分', '无“重新开始于 1”入口，只能对两项重新套用编号预设使其从 1 开始，同时缩进发生变化'],
  'C04-06': ['部分', '编号下拉的项目符号预设可把符号改成 ❖，但原 Symbol 字体与图片项目符号显示为方块，无自定义符号或图片符号入口'],
  'C05-01': ['可编辑', '右键 Section Settings 把 B5 节宽高改为 793.7×1122.5px、把横向节的 Orientation 改为 Portrait，两页均按新尺寸重排'],
  'C05-02': ['部分', '右键 Section Settings 把上边距改 120px、左边距改 113.4px 后版心随之变化，但面板无装订线设置'],
  'C05-03': ['部分', '右键 Section Settings 的 Section start 可把分节类型改为 Continuous，但插入菜单与右键均无插入分节符的入口'],
  'C06-01': ['部分', '双击页眉进入编辑，首页页眉追加“（已改）”成功，但在页眉页脚选项卡取消 Different first page 后首页页眉变为空白而非显示默认页眉'],
  'C06-02': ['可编辑', '双击页脚进入编辑，奇数页页脚与偶数页页脚分别输入文字，显示与导出（奇改/偶改）均正确'],
  'C06-04': ['部分', '右键 Section Settings 把起始页码改为 3 生效，但页眉页脚选项卡的 Page number 下拉只有当前页/总页数/更新域，无页码格式'],
  'C06-05': ['部分', '页眉页脚选项卡 Page number 可插入 Current page 并显示 3，但插入域后继续输入和插入 Total pages 落到错误位置，结果为“第 3 页 页 共 14”'],
  'C07-01': ['部分', '表格选项卡 Merge cells 合并 B5、C5 成功，但对 2×2 合并格点 Unmerge cells 无效，合并格仍保留'],
  'C07-02': ['可编辑', '右键 Insert → Insert row below 在标题行下插入新行，表格选项卡 Pin header up to this row 设置重复标题行，导出带 tblHeader'],
  'C07-07': ['仅保留', '固定列宽能显示，但拖动列边框未改变列宽，表格选项卡只有平均分布与列类型，无“根据内容调整”或列宽数值入口'],
  'C07-09': ['部分', '表格选项卡底纹把“纯色底纹”格改成蓝色生效，但边框颜色、Dashed 1.5pt 与外框设置未作用到表格，导出边框未变'],
  'C08-01': ['部分', '选中嵌入图片拖动控制点缩小成功，但浮动工具栏与 Edit Image 面板只有环绕、裁剪、排列，无替换图片入口'],
  'C08-02': ['可编辑', '图片浮动工具栏环绕按钮把四周型改为 Top and Bottom，并拖动图片换位，文字按上下型重排'],
  'C10-01': ['仅保留', '能新增 Heading 2 段落，但目录不随之更新，菜单与右键均无更新目录入口'],
  'C10-04': ['部分', '点击超链接弹出的编辑按钮把地址改为 https://example.com/edited 成功，但插入选项卡与右键均无书签入口'],
  'C11-01': ['不可用', '脚注编号显示为 1、2、3 而非 ①②③，插入菜单与右键均无插入或编辑脚注的入口'],
  'C12-01': ['不可用', '修订内容不显示修订标记，界面无审阅选项卡、无接受或拒绝修订入口'],
  'C12-05': ['不可用', '批注只显示锚点下划线，不显示批注卡片，界面无回复、解决或新建批注入口'],
  'C01-06': ['仅保留', '字符间距与缩放能显示并原样导出，但开始选项卡、右键与段落设置均无字符间距、缩放或位置入口，无法修改'],
  'C01-09': ['不可用', '着重号不显示，开始选项卡、右键与段落把手菜单也无着重号入口'],
  'C02-05': ['仅保留', '制表位排版能保留，但段落设置只有对齐、缩进、间距、行距，无制表位入口，标尺也不显示'],
  'C02-06': ['仅保留', '段落边框与底纹能保留，但段落设置无边框底纹，段落把手菜单 Colors 只有文字颜色与文字背景色'],
  'C02-07': ['仅保留', '分页控制属性能保留，但段落设置无与下段同页、段中不分页、段前分页开关；Insert → Breaks 也没有分页符'],
  'C02-10': ['仅保留', '大纲级别能保留，但段落设置无大纲级别，Heading 下拉只能套用标题样式，界面无导航窗格'],
  'C04-05': ['仅保留', '编号能显示并保留，但编号下拉只有预设，右键也无“正规形式编号”或多级列表定义入口'],
  'C05-04': ['部分', '右键 Section Settings 把两栏改 3 栏、Insert → Breaks → Column Break 插入分栏符，但导出仍是 2 栏且无新增分栏符；分隔线下拉无可选项，导出还丢了原有分隔线'],
  'C05-05': ['不可用', '文档网格节被排成每行一字，节设置只有栏、页面尺寸、方向、边距与起始页码，无每行字数、每页行数'],
  'C05-09': ['不可用', '双击页眉后文字水印只能当图片选中，浮动工具栏无改文字入口；图片水印选中按 Delete 后仍在，导出也还在；导出丢失了文字水印'],
  'C06-03': ['可编辑', 'Header & Footer 选项卡取消 Link to previous 后在第二节页眉输入文字再重新勾选，显示与导出均保留改动'],
  'C06-06': ['部分', '页眉表格“公开”格输入“（改）”显示与导出均生效，但页眉中的右上浮动图片拖不动，导出位置不变'],
  'C06-07': ['部分', 'Header & Footer 选项卡 Header top margin 37.8 改 50，导出 header=750；页眉页脚选项卡与段落设置都没有边框入口，页眉下边框线改不了'],
  'C07-05': ['不可用', '斜线表头的斜线不显示，表格选项卡与右键均无斜线或对角线边框入口'],
  'C07-06': ['仅保留', '单元格边距、垂直对齐与文字方向能保留，但表格选项卡只有底纹、边框、插删、合并、分布、表格对齐、排序等，无对应入口'],
  'C07-10': ['部分', '表格选项卡 Table alignment 把居中表格改 Align Right，导出 jc=right；无表格左缩进或环绕定位入口'],
  'C07-11': ['部分', '表格选项卡 Insert column right 插入一列，导出 7 列；Delete 菜单只有删行、删列、删表，无删除单元格'],
  'C08-05': ['部分', '选中矩形后在 Format Shape 选项卡把填充改红、线型改点线，双击形状输入文字；填充与文字导出保留，线型导出丢失'],
  'C08-08': ['部分', 'Format Shape 选项卡把浮动文本框边框改红，导出保留；双击文本框输入的“【已改】”在界面显示，但导出丢失'],
  'C08-12': ['部分', 'VML 椭圆可选中，在 Format Shape 选项卡把填充改绿并拖动；填充改动导出保留，但原形状显示有误，导出也改写成 DrawingML 嵌入形状'],
  'C09-01': ['可编辑', '双击图表打开图表编辑器，Customize 改标题、Data 把 120 改 200，显示与导出（图表标题与 c:v=200）均生效'],
  'C09-02': ['部分', '图表编辑器 Customize → Series 可改颜色和标记，界面上折线变红、标记变三角，但无法选择要改的系列；导出后颜色和标记都恢复原值'],
  'C09-03': ['可编辑', '图表编辑器 Customize → Pie 把标签位置改 Inside，Data 把 42 改 50；显示与导出均生效（导出 c:v=50、dLblPos=ctr）'],
  'C10-02': ['仅保留', '题注能显示并保留，但 Insert 选项卡与右键均无插入题注入口，编号是静态文字'],
  'C10-03': ['仅保留', '交叉引用文字能保留，但 Insert 选项卡与右键均无交叉引用或更新域入口'],
  'C11-02': ['可编辑', '点击页面底部脚注区可直接在续排的长脚注末尾输入文字，显示与导出 footnotes.xml 均生效'],
  'C11-03': ['仅保留', '尾注能显示并保留，但 Insert 选项卡与右键均无插入尾注或尾注位置设置入口'],
  'C12-02': ['不可用', '格式修订被直接接受，不显示修订标记，界面也无审阅选项卡'],
  'C12-06': ['不可用', '多作者修订不显示，无作者区分，也无按作者接受或拒绝的入口'],
  'C13-01': ['可编辑', '点击行内公式弹出 LaTeX 编辑框，E=mc² 改 E=Mc² 后点 Update，导出 OMML 保留'],
  'C13-02': ['可编辑', '点击显示公式在 LaTeX 编辑框把 c² 改 d²，编号 (2) 作为普通文字改 (3)，导出 OMML 与编号均保留'],
  'C13-03': ['可编辑', 'LaTeX 编辑框把分子 x+1 改 x+2、给根式加次数 3，导出 OMML 均保留'],
  'C13-04': ['部分', '矩阵可在 LaTeX 编辑框把 −1 改 −5 并导出保留，但分段函数显示为纯文本，点击无公式编辑框'],
  'C13-05': ['不可用', '积分等大型运算符公式显示为纯文本，点击不弹出公式编辑框'],
  'C13-06': ['不可用', '旧式公式对象被当作图片，只能选中拖动，双击只打开图片预览，导出成普通图片，OLE 对象丢失'],
  'C14-01': ['不可用', '拼音与基础文字被展开成同一行小字，界面无拼音指南入口'],
  'C15-01': ['可编辑', '纯文本控件输入文字、下拉列表选“选项三”、组合框选“北区”、日期控件选 20 日、勾选复选框，显示与导出 sdt 值均生效'],
}

/**
 * Read a PNG's height from its IHDR chunk.
 * @param {string} path PNG file.
 * @returns {Promise<number>} Height in pixels.
 */
async function pngHeight(path) {
  const b = await readFile(path)
  return b.readUInt32BE(20)
}

/**
 * Find grey gap bands between pages in the current viewport (rows with no white pixel across the canvas centre).
 * @param {import('@playwright/test').Page} page Univer page.
 * @returns {Promise<number[][]>} Bands as [startY, endY).
 */
async function gapBands(page) {
  const png = await page.screenshot()
  return page.evaluate(async data => {
    const img = new Image(); img.src = 'data:image/png;base64,' + data; await img.decode()
    const c = document.createElement('canvas'); c.width = img.width; c.height = img.height
    const ctx = c.getContext('2d'); ctx.drawImage(img, 0, 0)
    const px = ctx.getImageData(0, 0, c.width, c.height).data
    const white = (x, y) => { const i = (y * c.width + x) * 4; return px[i] > 250 && px[i + 1] > 250 && px[i + 2] > 250 }
    const rowWhite = y => { for (let x = 300; x < 1100; x += 3) if (white(x, y)) return true; return false }
    const bands = []; let s = -1
    for (let y = 230; y < c.height - 45; y++) { const w = rowWhite(y); if (!w && s < 0) s = y; if (w && s >= 0) { if (y - s >= 12) bands.push([s, y]); s = -1 } }
    return bands
  }, png.toString('base64'))
}

/**
 * Left and right page edges on one viewport row.
 * @param {import('@playwright/test').Page} page Univer page.
 * @param {number} y Viewport row inside the page.
 * @returns {Promise<{left: number, right: number}>} Edges in CSS pixels.
 */
async function pageEdges(page, y) {
  const png = await page.screenshot({ clip: { x: 0, y, width: 1500, height: 1 } })
  return page.evaluate(async data => {
    const img = new Image(); img.src = 'data:image/png;base64,' + data; await img.decode()
    const c = document.createElement('canvas'); c.width = img.width; c.height = 1
    const ctx = c.getContext('2d'); ctx.drawImage(img, 0, 0)
    const px = ctx.getImageData(0, 0, c.width, 1).data
    const w = x => px[x * 4] > 250 && px[x * 4 + 1] > 250 && px[x * 4 + 2] > 250
    let l = 0; while (l < c.width && !w(l)) l++
    let r = l; while (r < c.width && w(r)) r++
    return { left: l, right: r }
  }, png.toString('base64'))
}

/**
 * Editing session for one probe document.
 */
class Session {
  /**
   * @param {import('@playwright/test').Page} page Univer page.
   * @param {string} stem Document stem.
   * @param {number[]} heights Page heights (CSS px) from the render capture.
   * @param {string} dir Output edit directory.
   */
  constructor(page, stem, heights, dir) {
    /** Univer page. */
    this.page = page
    /** Document stem. */
    this.stem = stem
    /** Page heights in CSS pixels. */
    this.heights = heights
    /** Output directory. */
    this.dir = dir
    /** Page origin of the current probe page. */
    this.o = { x: 0, y: 0 }
    /** Observation log per probe. */
    this.log = {}
    /** Current probe id. */
    this.probe = ''
  }

  /**
   * Record an observation for the current probe.
   * @param {string} text Observation.
   * @returns {void}
   */
  note(text) { (this.log[this.probe] ??= []).push(text); console.log(`  [${this.probe}] ${text}`) }

  /**
   * Scroll so page k starts near y≈300 and remember its origin. Scrolling is done with the mouse wheel.
   * @param {number} k 1-based page number in the original document.
   * @param {number} [shift] Extra scroll in CSS px after landing (to show later parts of a page).
   * @returns {Promise<{x: number, y: number}>} Page origin in viewport CSS px.
   */
  async goto(k, shift = 0) {
    const { page } = this
    await page.mouse.move(650, 1000)
    for (let i = 0; i < 40; i++) { await page.mouse.wheel(0, -5000); await page.waitForTimeout(50) }
    await page.waitForTimeout(500)
    let target = 0
    for (let i = 0; i < k - 1; i++) target += this.heights[i] + GAP
    let delta = target - 54 + shift
    for (let attempt = 0; attempt < 6; attempt++) {
      if (Math.abs(delta) > 1) { await page.mouse.wheel(0, delta); await page.waitForTimeout(900) }
      const band = (await gapBands(page)).find(b => b[1] > 235 && b[1] < 700)
      if (band) {
        const e = await pageEdges(page, band[1] + 30)
        this.o = { x: e.left, y: band[1] }
        return this.o
      }
      delta = -150
    }
    throw new Error(`page ${k} not located`)
  }

  /**
   * Re-detect the page left edge after a side panel opened or closed (the canvas recentres).
   * @returns {Promise<void>}
   */
  async refreshX() {
    await this.page.waitForTimeout(500)
    const e = await pageEdges(this.page, this.o.y + 30)
    this.o.x = e.left
  }

  /**
   * Click at a page-relative point.
   * @param {number} x Page x.
   * @param {number} y Page y.
   * @param {object} [opts] Mouse options.
   * @returns {Promise<void>}
   */
  async click(x, y, opts) { await this.page.mouse.click(this.o.x + x, this.o.y + y, opts); await this.page.waitForTimeout(300) }

  /**
   * Drag between two page-relative points.
   * @param {number[]} a Start [x, y].
   * @param {number[]} b End [x, y].
   * @returns {Promise<void>}
   */
  async drag(a, b) {
    const { page, o } = this
    await page.mouse.move(o.x + a[0], o.y + a[1]); await page.mouse.down()
    await page.mouse.move(o.x + (a[0] + b[0]) / 2, o.y + (a[1] + b[1]) / 2, { steps: 5 })
    await page.mouse.move(o.x + b[0], o.y + b[1], { steps: 5 }); await page.mouse.up()
    await page.waitForTimeout(400)
  }

  /**
   * Save the before/after screenshot of the current probe (full viewport: toolbar, panels and page).
   * @param {'before'|'after'} when Phase.
   * @returns {Promise<void>}
   */
  async shot(when) { await this.page.screenshot({ path: join(this.dir, `${this.probe}-${when}.png`) }) }

  /**
   * Click an element at its centre with the mouse (some ribbon controls report themselves as disabled to
   * Playwright's actionability checks while being clickable).
   * @param {import('@playwright/test').Locator} locator Target.
   * @returns {Promise<void>}
   */
  async press(locator) {
    const b = await locator.first().boundingBox()
    if (!b) throw new Error('control not visible')
    await this.page.mouse.click(b.x + b.width / 2, b.y + b.height / 2); await this.page.waitForTimeout(700)
  }

  /**
   * Enter header/footer editing by double-clicking it, then place the caret by a single click and move to the end.
   * @param {number} x Page x of the double-click.
   * @param {number} y Page y of the header or footer line.
   * @param {number} caretX Page x of the caret click.
   * @returns {Promise<void>}
   */
  async editHeaderFooter(x, y, caretX) {
    await this.page.mouse.dblclick(this.o.x + x, this.o.y + y); await this.page.waitForTimeout(1200)
    await this.click(caretX, y); await this.page.waitForTimeout(500)
    await this.page.keyboard.press('End'); await this.page.waitForTimeout(300)
  }

  /**
   * Open a ribbon tab.
   * @param {string} name Tab title.
   * @returns {Promise<void>}
   */
  async tab(name) { await this.page.locator(`button[title="${name}"]`).click(); await this.page.waitForTimeout(400) }

  /**
   * Right-click at a page point and choose a context-menu entry.
   * @param {number} x Page x.
   * @param {number} y Page y.
   * @param {string} item Menu text.
   * @returns {Promise<void>}
   */
  async context(x, y, item) {
    await this.click(x, y)
    await this.click(x, y, { button: 'right' }); await this.page.waitForTimeout(500)
    await this.page.getByText(item, { exact: true }).last().click(); await this.page.waitForTimeout(900)
  }

  /**
   * Close the side panel if one is open (Escape is avoided: it also drops the panel state).
   * @returns {Promise<void>}
   */
  async closePanel() {
    const close = this.page.getByRole('button', { name: 'Close sidebar' })
    if (await close.isVisible().catch(() => false)) { await close.click(); await this.page.waitForTimeout(600) }
  }

  /**
   * Set a numeric input in the side panel.
   * @param {string|number} label Label text, or the input's index in the panel.
   * @param {string|number} value New value.
   * @returns {Promise<string>} Value read back from the input.
   */
  async panelInput(label, value) {
    const panel = this.page.locator(SIDEBAR)
    const input = typeof label === 'number' ? panel.locator('input').nth(label) : panel.locator(`xpath=.//*[normalize-space(text())="${label}"]/following::input[1]`).first()
    await input.click({ clickCount: 3 }); await input.fill(String(value)); await input.press('Enter')
    await this.page.waitForTimeout(600)
    return input.inputValue()
  }

  /**
   * Choose an option from a side-panel dropdown identified by its current text.
   * @param {RegExp} current Pattern matching the dropdown's current value.
   * @param {string} option Menu item text.
   * @returns {Promise<void>}
   */
  async panelSelect(current, option) {
    const trigger = this.page.locator(`${SIDEBAR} button`, { hasText: current }).first()
    const box = await trigger.boundingBox()
    await this.page.mouse.click(box.x + box.width / 2, box.y + box.height / 2); await this.page.waitForTimeout(500)
    await this.page.getByRole('menuitem', { name: option, exact: true }).or(this.page.getByRole('menuitemradio', { name: option, exact: true })).or(this.page.getByRole('option', { name: option, exact: true })).first().click()
    await this.page.waitForTimeout(800)
  }

  /**
   * Read the Start-tab font family and size boxes.
   * @returns {Promise<string>} "font / size".
   */
  async readFont() {
    const font = await this.page.getByRole('textbox', { name: 'Font', exact: true }).first().inputValue().catch(() => '?')
    const size = await this.page.getByRole('textbox', { name: 'Font size', exact: true }).first().inputValue().catch(() => '?')
    return `${font} / ${size}`
  }

  /**
   * Type into a Start-tab combo box (font family or size) and confirm.
   * @param {string} name Accessible name.
   * @param {string} value Text.
   * @returns {Promise<void>}
   */
  async combo(name, value) {
    const box = this.page.getByRole('textbox', { name, exact: true }).first()
    await box.click({ clickCount: 3 }); await box.fill(value); await box.press('Enter')
    await this.page.waitForTimeout(700)
  }

  /**
   * Pick the colour swatch nearest to an RGB target in the open colour popup.
   * @param {number[]} rgb Target colour.
   * @returns {Promise<string>} Picked swatch colour.
   */
  async swatch(rgb) {
    const pick = await this.page.evaluate(target => {
      const cands = [...document.querySelectorAll('body *')].filter(e => {
        const r = e.getBoundingClientRect(); const bg = getComputedStyle(e).backgroundColor
        return r.width >= 14 && r.width <= 30 && Math.abs(r.width - r.height) < 3 && r.y > 150 && /rgb\(/.test(bg) && e.children.length === 0
      }).map(e => { const r = e.getBoundingClientRect(); const m = getComputedStyle(e).backgroundColor.match(/\d+/g).map(Number); return { x: r.x + r.width / 2, y: r.y + r.height / 2, c: m.slice(0, 3) } })
      cands.sort((a, b) => a.c.reduce((s, v, i) => s + (v - target[i]) ** 2, 0) - b.c.reduce((s, v, i) => s + (v - target[i]) ** 2, 0))
      return cands[0]
    }, rgb)
    if (!pick) throw new Error('no swatch')
    await this.page.mouse.click(pick.x, pick.y); await this.page.waitForTimeout(600)
    return pick.c.join(',')
  }

  /**
   * Visible texts of open menus/popups (read only).
   * @returns {Promise<string[]>} Texts.
   */
  async menuTexts() {
    return this.page.evaluate(() => [...document.querySelectorAll('[role=menu] *, [role=listbox] *, [data-radix-popper-content-wrapper] *')].filter(e => e.children.length === 0 && e.getBoundingClientRect().width > 0 && (e.innerText || '').trim()).map(e => e.innerText.trim()))
  }

  /**
   * Click the last visible element whose own text equals the given text (inside an optional scope selector).
   * @param {string} text Exact text.
   * @param {string} [scope] CSS selector of the container.
   * @returns {Promise<void>}
   */
  async clickText(text, scope = 'body') {
    const b = await this.page.evaluate(([t, sc]) => {
      const e = [...document.querySelectorAll(`${sc} *`)].filter(e => (e.innerText || '').trim() === t && e.getBoundingClientRect().width > 0).pop()
      if (!e) return null
      const r = e.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2 }
    }, [text, scope])
    if (!b) throw new Error('text not found: ' + text)
    await this.page.mouse.click(b.x, b.y); await this.page.waitForTimeout(700)
  }

  /**
   * Visible texts and input values of the open dialog (read only).
   * @returns {Promise<string>} Joined texts.
   */
  async dialogTexts() {
    return (await this.page.locator('[role=dialog]').last().evaluate(d => [...d.querySelectorAll('*')].filter(e => e.children.length === 0 && e.getBoundingClientRect().width > 0 && ((e.innerText || '').trim() || e.tagName === 'INPUT')).map(e => e.tagName === 'INPUT' ? `[${e.value}]` : e.innerText.trim().slice(0, 20)))).join(' ')
  }

  /**
   * Set a chart-editor data cell (an input in the Data tab) identified by its current value.
   * @param {string} current Current value.
   * @param {string} value New value.
   * @returns {Promise<boolean>} Whether a matching cell was found.
   */
  async chartCell(current, value) {
    const inputs = this.page.locator('[role=dialog] input')
    const count = await inputs.count()
    for (let i = 0; i < count; i++) {
      if (await inputs.nth(i).inputValue() === current) {
        await inputs.nth(i).click({ clickCount: 3 }); await inputs.nth(i).fill(value); await inputs.nth(i).press('Tab')
        await this.page.waitForTimeout(400); return true
      }
    }
    return false
  }

  /**
   * Open the LaTeX popup of an equation by clicking it, rewrite its source and press Update.
   * @param {number} x Page x of the equation.
   * @param {number} y Page y of the equation.
   * @param {(src: string) => string} edit Source rewrite.
   * @returns {Promise<string>} "old → new", or a note that no popup opened.
   */
  async latex(x, y, edit) {
    await this.click(x, y); await this.page.waitForTimeout(900)
    const box = this.page.locator('textarea:visible').first()
    if (!await box.isVisible().catch(() => false)) return '点击后无 LaTeX 编辑框'
    const old = await box.inputValue()
    const next = edit(old)
    await box.fill(next); await this.page.waitForTimeout(300)
    await this.page.getByRole('button', { name: 'Update', exact: true }).click(); await this.page.waitForTimeout(1000)
    return `${old} → ${next}`
  }

  /**
   * Set a numeric input that follows a label anywhere on the page (ribbon or panel).
   * @param {string} label Label text.
   * @param {string|number} value New value.
   * @returns {Promise<string>} Value read back.
   */
  async labelInput(label, value) {
    const input = this.page.locator(`xpath=//*[normalize-space(text())="${label}"]/following::input[1]`).first()
    await input.click({ clickCount: 3 }); await input.fill(String(value)); await input.press('Enter')
    await this.page.waitForTimeout(700)
    return input.inputValue()
  }

  /**
   * Open a ribbon split button's dropdown by clicking the right edge of the control.
   * @param {string} cmd data-u-command of the control.
   * @returns {Promise<void>}
   */
  async arrow(cmd) {
    const b = await this.page.locator(`[data-u-command="${cmd}"]`).boundingBox()
    await this.page.mouse.click(b.x + b.width - 6, b.y + b.height / 2); await this.page.waitForTimeout(600)
  }
}

/**
 * Probe operations per document: page number in the original document and the UI steps.
 * Probes in one document run from the last page to the first, so an edit never shifts a page still to be visited.
 * @type {Record<string, {id: string, page: number, run: (s: Session) => Promise<void>}[]>}
 */
const PLAN = {
  'C01-字符格式': [
    { id: 'C01-01', page: 1, run: async s => {
      await s.drag([263, 178], [394, 178])
      await s.page.getByRole('button', { name: 'Font', exact: true }).first().click(); await s.page.waitForTimeout(500)
      s.note('字体下拉：' + (await s.menuTexts()).join('/'))
      await s.page.keyboard.press('Escape'); await s.page.waitForTimeout(300)
      await s.combo('Font', '黑体'); s.note('中文段字体框：' + await s.readFont())
      await s.drag([398, 178], [588, 178]); await s.combo('Font', 'Arial'); s.note('英文段字体框：' + await s.readFont())
      await s.click(300, 178); s.note('回读中文处：' + await s.readFont()); await s.click(450, 178); s.note('回读英文处：' + await s.readFont())
    } },
    { id: 'C01-02', page: 2, run: async s => {
      await s.drag([97, 603], [242, 603]); s.note('原字号：' + await s.readFont())
      await s.combo('Font size', '小四'); s.note('输入“小四”后：' + await s.readFont())
      await s.combo('Font size', '12'); s.note('改 12 磅（小四）后：' + await s.readFont())
      await s.combo('Font size', '20'); s.note('改 20 磅后：' + await s.readFont())
    } },
    { id: 'C01-03', page: 3, run: async s => {
      await s.drag([137, 177], [468, 177])
      const u = s.page.getByRole('button', { name: 'Underline', exact: true }).first()
      s.note('下划线入口只有开关按钮，旁边无线型/颜色下拉：' + JSON.stringify(await s.page.locator('[aria-label^="Underline"]').evaluateAll(es => es.map(e => e.getAttribute('aria-label')))))
      await u.hover(); await s.page.waitForTimeout(400)
      await s.click(484, 293); await s.page.keyboard.press('End'); await s.page.keyboard.insertText('【已编辑】')
    } },
    { id: 'C01-04', page: 4, run: async s => {
      await s.drag([97, 177], [150, 177])
      s.note('删除线入口只有单删除线开关，无双删除线：' + JSON.stringify(await s.page.locator('[aria-label*="trike"]').evaluateAll(es => es.map(e => e.getAttribute('aria-label')))))
      await s.drag([166, 206], [496, 206]); await s.page.getByRole('button', { name: 'Strikethrough', exact: true }).first().click(); await s.page.waitForTimeout(600)
      s.note('选中双删除线文字点“删除线”一次')
    } },
    { id: 'C01-05', page: 5, run: async s => {
      await s.drag([219, 176], [227, 176]); await s.page.getByRole('button', { name: 'Subscript', exact: true }).first().click(); await s.page.waitForTimeout(600)
      s.note('选中 m² 的“2”点下标；无位置提升/降低入口（右键段落设置也无字符位置）')
    } },
    { id: 'C01-07', page: 7, run: async s => {
      await s.drag([193, 178], [522, 178])
      await s.page.getByRole('button', { name: 'Text Background color More', exact: true }).first().click(); await s.page.waitForTimeout(500)
      s.note('黄色改绿色，取色：' + await s.swatch([16, 185, 80]))
      await s.drag([166, 264], [495, 264])
      await s.page.getByRole('button', { name: 'Text Background color More', exact: true }).first().click(); await s.page.waitForTimeout(500)
      s.note('图案底纹行加底色（灰）：' + await s.swatch([205, 208, 216]))
      await s.click(600, 400)
    } },
  ],
  'C02-段落': [
    { id: 'C02-01', page: 1, run: async s => {
      await s.context(400, 269, 'Paragraph Settings')
      const labels = await s.page.locator(`${SIDEBAR} button[aria-label]`).evaluateAll(es => es.map(e => e.getAttribute('aria-label')))
      s.note('段落设置对齐只有：' + labels.join('/'))
      await s.page.locator('[data-u-command="doc.command.align-action"]').click(); await s.page.waitForTimeout(500)
      s.note('工具栏对齐下拉：' + (await s.menuTexts()).join('/'))
      await s.page.keyboard.press('Escape')
    } },
    { id: 'C02-02', page: 2, run: async s => {
      await s.context(400, 289, 'Paragraph Settings')
      s.note('原值 首行/悬挂/左：' + [await s.page.locator(SIDEBAR).locator('input').nth(2).inputValue(), await s.page.locator(SIDEBAR).locator('input').nth(3).inputValue(), await s.page.locator(SIDEBAR).locator('input').nth(0).inputValue()].join('/'))
      s.note('首行设 0 → ' + await s.panelInput(2, 0))
      s.note('悬挂设 28 → ' + await s.panelInput(3, 28))
      s.note('左缩进设 56 → ' + await s.panelInput(0, 56))
    } },
    { id: 'C02-03', page: 3, run: async s => {
      await s.context(400, 273, 'Paragraph Settings')
      await s.panelSelect(/Multi Space|At Least|Exactly/, 'Exactly (px)')
      s.note('1.5 倍段改固定值 26.67px(20 磅) → ' + await s.panelInput('Line Space', 26.67))
      await s.refreshX()
      await s.click(400, 499)
      await s.page.waitForTimeout(600)
      await s.panelSelect(/Multi Space|At Least|Exactly/, 'Multi Space')
      s.note('最小值段改多倍 2 → ' + await s.panelInput('Line Space', 2))
    } },
    { id: 'C02-04', page: 4, run: async s => {
      await s.context(200, 250, 'Paragraph Settings')
      s.note('段前原值：' + await s.page.locator(SIDEBAR).locator('input').nth(4).inputValue())
      s.note('段前改 16px(12 磅) → ' + await s.panelInput(4, 16))
      s.note('段后改 12px → ' + await s.panelInput(5, 12))
    } },
    { id: 'C02-09', page: 13, run: async s => {
      await s.context(300, 250, 'Paragraph Settings')
      s.note('段落设置只有“Allow Latin text to wrap in the middle of a word”，无标点挤压/中西文自动加空开关')
    } },
  ],
  'C03-样式': [
    { id: 'C03-01', page: 1, run: async s => {
      await s.click(200, 277)
      await s.page.getByRole('button', { name: 'Heading' }).first().click(); await s.page.waitForTimeout(500)
      s.note('样式下拉只能套用：' + (await s.menuTexts()).join('/') + '；右键与面板均无修改样式入口')
    } },
    { id: 'C03-02', page: 2, run: async s => {
      await s.click(200, 198)
      await s.page.getByRole('button', { name: 'Heading' }).first().click(); await s.page.waitForTimeout(500)
      s.note('样式下拉只能套用，无修改“正文”样式入口：' + (await s.menuTexts()).join('/'))
    } },
    { id: 'C03-05', page: 5, run: async s => {
      await s.drag([97, 198], [388, 198]); s.note('清除前：' + await s.readFont())
      await s.page.locator('[data-u-command="ui.command.clear-formatting"]').click(); await s.page.waitForTimeout(800)
      await s.click(150, 198); s.note('清除后：' + await s.readFont())
    } },
  ],
  'C04-编号与列表': [
    { id: 'C04-01', page: 1, run: async s => {
      await s.click(214, 198); await s.page.keyboard.press('End'); await s.page.keyboard.press('Enter'); await s.page.waitForTimeout(400)
      await s.page.keyboard.press('Tab'); await s.page.waitForTimeout(800)
      await s.page.keyboard.insertText('新增条目'); await s.page.waitForTimeout(800)
      s.note('在“1.1 适用范围”后回车，空项按 Tab 降级后输入“新增条目”')
    } },
    { id: 'C04-02', page: 2, run: async s => {
      await s.click(164, 177)
      await s.page.getByRole('button', { name: 'Ordered list More', exact: true }).first().click(); await s.page.waitForTimeout(600)
      s.note('编号下拉只有 6 个西文预设（1./1)/1.1./A./01.），无“第一、”与起始值；右键无编号选项')
    } },
    { id: 'C04-03', page: 3, run: async s => {
      await s.click(200, 318)
      await s.page.getByRole('button', { name: 'Heading' }).first().click(); await s.page.waitForTimeout(500)
      await s.page.getByText('Heading 2', { exact: true }).last().click(); await s.page.waitForTimeout(800)
      s.note('正文段落套用 Heading 2')
    } },
    { id: 'C04-04', page: 4, run: async s => {
      await s.drag([135, 268], [240, 289])
      await s.page.getByRole('button', { name: 'Ordered list More', exact: true }).first().click(); await s.page.waitForTimeout(600)
      await s.page.mouse.click(543, 268); await s.page.waitForTimeout(800)
      s.note('选中“继续编号”两项重新套用编号预设（界面无“重新开始于 1”）')
    } },
    { id: 'C04-06', page: 6, run: async s => {
      await s.click(175, 200)
      await s.page.getByRole('button', { name: 'Unordered list More', exact: true }).first().click(); await s.page.waitForTimeout(600)
      await s.page.mouse.click(668, 240); await s.page.waitForTimeout(800)
      s.note('选第二个项目符号预设（❖ ➢ ■）')
    } },
  ],
  'C05-页面与分节': [
    { id: 'C05-01', page: 3, run: async s => {
      await s.context(300, 200, 'Section Settings')
      s.note('B5 节原宽高：' + await s.page.locator(SIDEBAR).locator('input').nth(2).inputValue() + ' × ' + await s.page.locator(SIDEBAR).locator('input').nth(3).inputValue())
      s.note('B5 节宽改 793.7 → ' + await s.panelInput(2, 793.7))
      s.note('B5 节高改 1122.5 → ' + await s.panelInput(3, 1122.5))
      await s.closePanel()
      await s.goto(2)
      await s.context(300, 200, 'Section Settings')
      await s.panelSelect(/Landscape|Portrait|Multiple/, 'Portrait')
      s.note('横向节方向改 Portrait；方向框：' + await s.page.locator(`${SIDEBAR} button`, { hasText: /Landscape|Portrait|Multiple/ }).first().innerText())
    } },
    { id: 'C05-02', page: 4, run: async s => {
      await s.context(300, 250, 'Section Settings')
      s.note('左边距改 113.4px(3 cm) → ' + await s.panelInput(6, 113.4))
      s.note('上边距改 120px → ' + await s.panelInput(4, 120))
      s.note('节设置与 View→Page Setup 均无装订线位置/宽度')
    } },
    { id: 'C05-03', page: 5, run: async s => {
      await s.context(300, 220, 'Section Settings')
      s.note('原节开始：' + await s.page.locator(`${SIDEBAR} button`, { hasText: /Unspecified|Continuous|Next|page/ }).first().innerText())
      await s.panelSelect(/Unspecified|Continuous|Next page|Next column|Even page|Odd page/, 'Continuous')
      s.note('节开始改 Continuous；插入分节符：Insert 选项卡与右键均无分节符入口')
      await s.page.mouse.wheel(0, -500); await s.page.waitForTimeout(800)
    } },
  ],
  'C06-页眉页脚与页码': [
    { id: 'C06-01', page: 1, run: async s => {
      await s.editHeaderFooter(400, 64, 500)
      await s.page.keyboard.insertText('（已改）'); await s.page.waitForTimeout(500)
      await s.tab('Header & Footer')
      await s.press(s.page.getByText('Different first page', { exact: true }))
      s.note('双击进入页眉，在首页页眉末尾输入“（已改）”，再取消“Different first page”')
    } },
    { id: 'C06-02', page: 3, run: async s => {
      await s.editHeaderFooter(600, 1048, 690)
      await s.page.keyboard.insertText('（奇改）'); await s.page.waitForTimeout(500)
      await s.goto(4)
      await s.editHeaderFooter(150, 1048, 186)
      await s.page.keyboard.insertText('（偶改）'); await s.page.waitForTimeout(500)
      s.note('奇数页页脚与偶数页页脚各输入文字')
    } },
    { id: 'C06-04', page: 7, run: async s => {
      await s.editHeaderFooter(400, 1048, 404)
      await s.tab('Header & Footer')
      await s.press(s.page.getByText('Page number', { exact: true }))
      s.note('页码下拉：' + (await s.menuTexts()).join('/') + '，无页码格式')
      await s.page.keyboard.press('Escape'); await s.page.waitForTimeout(300)
      await s.press(s.page.getByText('Close header & footer', { exact: true }))
      await s.context(300, 180, 'Section Settings')
      s.note('起始页码改 3 → ' + await s.panelInput(8, 3))
    } },
    { id: 'C06-05', page: 11, run: async s => {
      await s.editHeaderFooter(400, 1048, 480)
      await s.page.keyboard.press('Enter')
      await s.page.keyboard.insertText('第 ')
      await s.tab('Header & Footer')
      await s.press(s.page.getByText('Page number', { exact: true }))
      await s.press(s.page.getByText('Current page', { exact: true }))
      // After a field is inserted the caret is not left behind it; click the end of the new footer line again.
      await s.page.waitForTimeout(800); await s.click(700, 1048); await s.page.keyboard.press('End')
      await s.page.keyboard.insertText(' 页 共 ')
      await s.press(s.page.getByText('Page number', { exact: true }))
      await s.press(s.page.getByText('Total pages', { exact: true }))
      await s.page.waitForTimeout(800); await s.click(700, 1048); await s.page.keyboard.press('End')
      await s.page.keyboard.insertText(' 页'); await s.page.waitForTimeout(500)
      s.note('页脚新起一行输入“第 [Current page] 页 共 [Total pages] 页”（Header & Footer → Page number；插入域后光标不在域后，需再点行尾）')
    } },
  ],
  'C07-表格': [
    { id: 'C07-01', page: 1, run: async s => {
      await s.click(575, 222)
      await s.tab('Table')
      await s.press(s.page.locator('[data-u-command="docs-table.command.unmerge-cells.unmergeCells"]'))
      s.note('2×2 合并格点“Unmerge cells”')
      await s.drag([235, 247], [350, 247])
      await s.press(s.page.locator('[data-u-command="docs-table.command.merge-cells.mergeCells"]'))
      s.note('选中 B5、C5 点“Merge cells”')
    } },
    { id: 'C07-02', page: 2, run: async s => {
      await s.context(150, 220, 'Insert')
      await s.page.getByText('Insert row below', { exact: true }).click(); await s.page.waitForTimeout(800)
      s.note('右键第二标题行 → Insert → Insert row below')
      await s.click(150, 220)
      await s.tab('Table')
      await s.press(s.page.locator('[data-u-command="docs-table.command.set-header-row-count.pinHeaderRows"]'))
      s.note('在第二标题行点“Pin header up to this row”（重复标题行入口）')
    } },
    { id: 'C07-07', page: 10, run: async s => {
      await s.drag([176, 225], [226, 225])
      s.note('拖动第一表第 1、2 列间边框右移 50px')
      await s.click(300, 225); await s.tab('Table')
      await s.page.locator('[data-u-command="docs-table-ui.menu.column-type"]').click().catch(() => {}); await s.page.waitForTimeout(500)
      s.note('Set column type 菜单：' + (await s.menuTexts()).join('/') + '；无“根据内容调整”')
      await s.page.keyboard.press('Escape')
    } },
    { id: 'C07-09', page: 12, run: async s => {
      await s.click(300, 261); await s.tab('Table')
      await s.page.getByRole('button', { name: 'Table background color More', exact: true }).first().click(); await s.page.waitForTimeout(500)
      s.note('“纯色底纹”格改底色：' + await s.swatch([59, 130, 246]))
      await s.click(300, 261)
      await s.page.getByRole('button', { name: 'Border color More', exact: true }).first().click(); await s.page.waitForTimeout(500)
      s.note('边框颜色：' + await s.swatch([220, 38, 38]))
      const arrow = async cmd => { const b = await s.page.locator(`[data-u-command="${cmd}"]`).boundingBox(); await s.page.mouse.click(b.x + b.width - 6, b.y + b.height / 2); await s.page.waitForTimeout(500) }
      await arrow('docs-table.command.set-table-border-style'); await s.page.getByText('Dashed', { exact: true }).last().click(); await s.page.waitForTimeout(500)
      await arrow('docs-table.command.set-table-border-width'); await s.page.getByText('1.5pt', { exact: true }).last().click(); await s.page.waitForTimeout(500)
      await s.click(300, 261)
      await arrow('docs-table-ui.ribbon.border')
      // Second row, second icon of the borders grid: outer border of the selection.
      await s.page.mouse.click(158, 283); await s.page.waitForTimeout(800)
      s.note('边框线型 Dashed、宽 1.5pt，Borders 选外框')
    } },
  ],
  'C08-图片与绘图': [
    { id: 'C08-01', page: 1, run: async s => {
      await s.click(400, 450)
      await s.drag([627, 622], [527, 547])
      s.note('选中嵌入图片拖右下角控制点缩小')
      await s.click(400, 420)
      await s.page.locator('button:has(svg.univerjs-icon-doc-setting-icon)').click().catch(() => {}); await s.page.waitForTimeout(900)
      s.note('图片浮动工具栏只有环绕/设置/裁剪/删除，Edit Image 面板无替换图片')
    } },
    { id: 'C08-02', page: 2, run: async s => {
      await s.click(60, 215)
      await s.page.locator('button:has(svg[class*="univerjs-icon-wrap"])').first().click(); await s.page.waitForTimeout(500)
      await s.page.getByText('Top and Bottom', { exact: true }).last().click(); await s.page.waitForTimeout(900)
      s.note('四周型图片改 Top and Bottom')
      await s.drag([60, 215], [300, 330])
      s.note('拖动该浮动图片到右下')
    } },
  ],
  'C10-域与引用': [
    { id: 'C10-01', page: 1, run: async s => {
      await s.click(420, 508); await s.page.keyboard.press('End'); await s.page.keyboard.press('Enter')
      await s.page.keyboard.insertText('1.3 新增标题')
      await s.page.getByRole('button', { name: 'Heading' }).first().click(); await s.page.waitForTimeout(400)
      await s.page.getByText('Heading 2', { exact: true }).last().click(); await s.page.waitForTimeout(800)
      await s.click(300, 248, { button: 'right' }); await s.page.waitForTimeout(500)
      s.note('新增 Heading 2 段；目录右键菜单：' + (await s.menuTexts()).join('/') + '，无更新目录')
    } },
    { id: 'C10-04', page: 4, run: async s => {
      await s.click(220, 178); await s.page.waitForTimeout(800)
      await s.page.locator('button:has(svg[class*="univerjs-icon-write"]), button:has(svg[class*="edit"])').first().click().catch(e => s.note('编辑按钮未找到 ' + e.message.slice(0, 60)))
      await s.page.waitForTimeout(700)
      const inputs = s.page.locator('input:visible')
      const n = await inputs.count(); const vals = []
      for (let i = 0; i < n; i++) vals.push(await inputs.nth(i).inputValue())
      s.note('链接编辑框：' + JSON.stringify(vals))
      const link = inputs.filter({ hasNot: s.page.locator('xx') })
      for (let i = 0; i < n; i++) if (/example\.com/.test(vals[i])) { await inputs.nth(i).fill('https://example.com/edited'); break }
      await s.page.getByRole('button', { name: /Confirm|确定|OK/ }).first().click().catch(() => s.page.keyboard.press('Enter'))
      await s.page.waitForTimeout(800)
      await s.click(220, 178); await s.page.waitForTimeout(800)
      s.note('链接改为 https://example.com/edited；Insert 选项卡与右键无书签入口')
      void link
    } },
  ],
  'C11-脚注与尾注': [
    { id: 'C11-01', page: 1, run: async s => {
      await s.click(300, 200); await s.tab('Insert')
      s.note('Insert 选项卡只有 Image/Add link/Insert chart/Horizontal line，无脚注；右键也无')
    } },
  ],
  'C12-审阅': [
    { id: 'C12-01', page: 1, run: async s => {
      await s.click(300, 178); await s.click(300, 178, { button: 'right' }); await s.page.waitForTimeout(500)
      s.note('修订未显示（删除文字不见、插入无标记），右键无接受/拒绝：' + (await s.menuTexts()).join('/'))
    } },
    { id: 'C12-05', page: 5, run: async s => {
      await s.click(300, 178); await s.page.waitForTimeout(800)
      await s.click(300, 178, { button: 'right' }); await s.page.waitForTimeout(500)
      s.note('批注只显示锚点下划线，点击不出批注卡；右键无批注入口：' + (await s.menuTexts()).join('/'))
    } },
  ],
}

/**
 * Operations for the probes added when the weight-3 set grew to 73 (C01–C16). Merged into PLAN per document.
 * @type {Record<string, {id: string, page: number, run: (s: Session) => Promise<void>}[]>}
 */
const PLAN_ADDED = {
  'C01-字符格式': [
    { id: 'C01-06', page: 6, run: async s => {
      await s.drag([97, 178], [650, 178])
      await s.click(400, 178, { button: 'right' }); await s.page.waitForTimeout(500)
      s.note('选中加宽段，右键菜单：' + (await s.menuTexts()).join('/') + '；开始选项卡与段落设置均无字符间距与缩放入口')
      await s.page.keyboard.press('Escape')
    } },
    { id: 'C01-09', page: 9, run: async s => {
      await s.drag([97, 178], [430, 178])
      s.note('着重号既不显示，开始选项卡、右键与段落把手菜单也无着重号入口')
    } },
  ],
  'C02-段落': [
    { id: 'C02-05', page: 5, run: async s => {
      await s.context(150, 248, 'Paragraph Settings')
      s.note('段落设置只有对齐、缩进、间距、行距，无制表位入口；标尺不显示')
    } },
    { id: 'C02-06', page: 6, run: async s => {
      await s.context(300, 220, 'Paragraph Settings')
      s.note('段落设置无边框与底纹；段落把手菜单 Colors 只有文字颜色与文字背景色')
    } },
    { id: 'C02-07', page: 7, run: async s => {
      await s.context(300, 178, 'Paragraph Settings')
      s.note('段落设置无与下段同页、段中不分页、段前分页开关；Insert → Breaks 只有分栏符与分节符，无分页符')
    } },
    { id: 'C02-10', page: 14, run: async s => {
      await s.context(150, 199, 'Paragraph Settings')
      s.note('段落设置无大纲级别；Heading 下拉只能套用标题样式，界面无导航窗格')
    } },
  ],
  'C04-编号与列表': [
    { id: 'C04-05', page: 5, run: async s => {
      await s.click(200, 219)
      await s.page.getByRole('button', { name: 'Ordered list More', exact: true }).first().click(); await s.page.waitForTimeout(600)
      s.note('编号下拉只有预设，无“正规形式编号”或多级列表定义入口；右键也无')
    } },
  ],
  'C05-页面与分节': [
    { id: 'C05-04', page: 9, run: async s => {
      await s.context(300, 250, 'Section Settings')
      s.note('两栏节原栏数：' + await s.page.locator(SIDEBAR).locator('input').nth(0).inputValue())
      s.note('栏数改 3 → ' + await s.panelInput('Column count', 3))
      const sep = s.page.locator(`xpath=//*[normalize-space(text())="Separator"]/following::*[normalize-space(text())="None"][1]`).first()
      const box = await sep.boundingBox()
      await s.page.mouse.click(box.x + box.width / 2, box.y + box.height / 2); await s.page.waitForTimeout(500)
      const opts = await s.menuTexts(); s.note('分隔线选项：' + opts.join('/'))
      const pick = opts.find(t => t !== 'None' && t !== 'Separator')
      if (pick) { await s.clickText(pick); s.note('分隔线改为 ' + pick) }
      await s.closePanel()
      await s.click(330, 343); await s.page.keyboard.press('End')
      await s.tab('Insert')
      await s.press(s.page.locator('[data-u-command="doc.menu.breaks"]'))
      await s.page.getByText('Column Break', { exact: true }).click(); await s.page.waitForTimeout(900)
      s.note('在第二栏段末用 Insert → Breaks → Column Break 插入分栏符')
    } },
    { id: 'C05-05', page: 10, run: async s => {
      await s.context(110, 200, 'Section Settings')
      s.note('文档网格节按每行一字排版；节设置只有栏、页面尺寸、方向、边距与起始页码，无每行字数、每页行数')
    } },
    { id: 'C05-09', page: 37, run: async s => {
      await s.page.mouse.dblclick(s.o.x + 400, s.o.y + 40); await s.page.waitForTimeout(1200)
      await s.click(220, 88); await s.page.waitForTimeout(600)
      s.note('文字水印在页眉中被当作图片对象选中，浮动工具栏只有环绕/裁剪/删除，无改文字入口')
      await s.page.mouse.dblclick(s.o.x + 220, s.o.y + 88); await s.page.waitForTimeout(800)
      await s.page.keyboard.insertText('（改）'); await s.page.waitForTimeout(600)
      await s.press(s.page.getByText('Close header & footer', { exact: true }))
      await s.goto(38)
      await s.page.mouse.dblclick(s.o.x + 400, s.o.y + 40); await s.page.waitForTimeout(1200)
      await s.click(300, 250); await s.page.waitForTimeout(600)
      await s.page.keyboard.press('Delete'); await s.page.waitForTimeout(900)
      s.note('第 38 页双击页眉，选中图片水印按 Delete 删除')
      await s.press(s.page.getByText('Close header & footer', { exact: true }))
    } },
  ],
  'C06-页眉页脚与页码': [
    { id: 'C06-03', page: 6, run: async s => {
      await s.editHeaderFooter(400, 64, 600)
      await s.tab('Header & Footer')
      s.note('第二节页眉 Link to previous 原状态：' + await s.page.getByRole('checkbox', { name: 'Link to previous' }).isChecked().catch(() => '?'))
      await s.press(s.page.getByText('Link to previous', { exact: true }))
      await s.click(600, 64); await s.page.keyboard.press('End'); await s.page.keyboard.insertText('（断开后改）'); await s.page.waitForTimeout(600)
      s.note('取消 Link to previous 后在第二节页眉输入“（断开后改）”')
      await s.goto(6)
      await s.editHeaderFooter(400, 64, 600)
      await s.tab('Header & Footer')
      await s.press(s.page.getByText('Link to previous', { exact: true }))
      s.note('再勾选 Link to previous 恢复链接')
    } },
    { id: 'C06-06', page: 13, run: async s => {
      await s.page.mouse.dblclick(s.o.x + 300, s.o.y + 90); await s.page.waitForTimeout(1200)
      await s.click(680, 50); await s.page.waitForTimeout(500)
      await s.drag([680, 50], [560, 50])
      s.note('页眉编辑中选中右上浮动图片向左拖动 120px')
      await s.click(600, 124); await s.page.keyboard.press('End'); await s.page.keyboard.insertText('（改）'); await s.page.waitForTimeout(600)
      s.note('页眉表格“公开”格末尾输入“（改）”')
    } },
    { id: 'C06-07', page: 14, run: async s => {
      await s.editHeaderFooter(400, 45, 520)
      await s.tab('Header & Footer')
      s.note('页眉距边界原值：' + await s.page.locator('xpath=//*[normalize-space(text())="Header top margin(px)"]/following::input[1]').inputValue())
      s.note('Header top margin 改 50 → ' + await s.labelInput('Header top margin(px)', 50))
      s.note('页眉页脚选项卡与段落设置均无段落边框入口，页眉下边框线无法修改')
    } },
  ],
  'C07-表格': [
    { id: 'C07-05', page: 8, run: async s => {
      await s.click(130, 218); await s.click(130, 218, { button: 'right' }); await s.page.waitForTimeout(500)
      s.note('斜线表头的斜线不显示；右键：' + (await s.menuTexts()).join('/') + '，表格选项卡无斜线或边框对角线入口')
      await s.page.keyboard.press('Escape')
    } },
    { id: 'C07-06', page: 9, run: async s => {
      await s.click(150, 340); await s.tab('Table')
      s.note('表格选项卡只有底纹、边框、插入删除、合并、平均分布、表格对齐、排序、列类型、标题行，无单元格边距、垂直对齐与文字方向')
    } },
    { id: 'C07-10', page: 13, run: async s => {
      await s.click(300, 270); await s.tab('Table')
      await s.arrow('docs-table-ui.ribbon.align')
      s.note('表格对齐选项：' + (await s.menuTexts()).join('/'))
      await s.page.getByText('Align Right', { exact: true }).last().click(); await s.page.waitForTimeout(900)
      s.note('居中表格改 Align Right；无表格左缩进入口')
    } },
    { id: 'C07-11', page: 14, run: async s => {
      await s.click(330, 201); await s.tab('Table')
      await s.arrow('docs-table-ui.ribbon.insert')
      await s.page.getByText('Insert column right', { exact: true }).last().click(); await s.page.waitForTimeout(900)
      s.note('在“1-3”格 Insert column right 插入一列')
      await s.arrow('docs-table-ui.ribbon.delete')
      s.note('删除菜单：' + (await s.menuTexts()).join('/') + '，无删除单元格')
      await s.page.keyboard.press('Escape')
    } },
  ],
  'C08-图片与绘图': [
    { id: 'C08-05', page: 6, run: async s => {
      await s.goto(6)
      await s.click(150, 245); await s.page.waitForTimeout(600); await s.press(s.page.locator('button:visible', { hasText: /^Format Shape$/ })); await s.page.waitForTimeout(600)
      await s.press(s.page.getByText('Fill', { exact: true }))
      await s.press(s.page.getByText('Solid', { exact: true }))
      const chip = s.page.locator('xpath=//*[normalize-space(text())="Color"]/following::button[1]').first()
      await chip.click().catch(() => {}); await s.page.waitForTimeout(500)
      s.note('纯色矩形填充改红：' + await s.swatch([220, 38, 38]).catch(e => e.message))
      await s.page.keyboard.press('Escape'); await s.click(150, 245); await s.press(s.page.locator('button:visible', { hasText: /^Format Shape$/ })); await s.page.waitForTimeout(600)
      await s.press(s.page.getByText('Line', { exact: true }))
      const dashes = s.page.locator('xpath=//*[normalize-space(text())="Width"]/preceding::button[position()<=4]')
      s.note('线型按钮数：' + await dashes.count())
      await dashes.nth(2).click().catch(e => s.note('线型点击失败 ' + e.message.slice(0, 60))); await s.page.waitForTimeout(600)
      s.note('线条选第三种（点线）')
      await s.page.keyboard.press('Escape')
      await s.page.mouse.dblclick(s.o.x + 150, s.o.y + 245); await s.page.waitForTimeout(800)
      await s.page.keyboard.press('End'); await s.page.keyboard.insertText('（改）'); await s.page.waitForTimeout(600)
      s.note('双击形状在形状文字末尾输入“（改）”')
    } },
    { id: 'C08-08', page: 9, run: async s => {
      await s.click(600, 230); await s.page.waitForTimeout(600)
      await s.press(s.page.getByText('Line', { exact: true }))
      s.note('浮动文本框边框改红：' + await s.swatch([220, 38, 38]).catch(e => e.message))
      await s.page.keyboard.press('Escape')
      await s.page.mouse.dblclick(s.o.x + 600, s.o.y + 200); await s.page.waitForTimeout(800)
      await s.page.keyboard.press('End'); await s.page.keyboard.insertText('【已改】'); await s.page.waitForTimeout(600)
      s.note('双击浮动文本框在首段末尾输入“【已改】”')
      await s.page.keyboard.press('Escape'); await s.page.keyboard.press('Escape'); await s.click(300, 1000)
    } },
    { id: 'C08-12', page: 13, run: async s => {
      await s.click(160, 230); await s.page.waitForTimeout(700)
      const fmt = await s.page.locator('button[title="Format Shape"]').isVisible().catch(() => false)
      s.note('点击 VML 椭圆后出现 Format Shape 选项卡：' + fmt)
      if (fmt) {
        await s.press(s.page.getByText('Fill', { exact: true }))
        await s.press(s.page.getByText('Solid', { exact: true }))
        await s.page.locator('xpath=//*[normalize-space(text())="Color"]/following::button[1]').first().click().catch(() => {}); await s.page.waitForTimeout(500)
        s.note('椭圆填充改绿：' + await s.swatch([16, 185, 80]).catch(e => e.message))
        await s.page.keyboard.press('Escape')
      }
      await s.drag([160, 230], [300, 230])
      s.note('拖动 VML 椭圆向右 140px')
    } },
  ],
  'C09-图表': [
    { id: 'C09-01', page: 1, run: async s => {
      await s.page.mouse.dblclick(s.o.x + 400, s.o.y + 330); await s.page.waitForTimeout(1500)
      await s.clickText('Customize', '[role=dialog]')
      await s.clickText('Chart and axis titles', '[role=dialog]')
      s.note('标题面板：' + (await s.dialogTexts()).slice(0, 300))
      s.note('标题改“各地区季度销售额（已改）”：' + await s.chartCell('各地区季度销售额（万元）', '各地区季度销售额（已改）'))
      await s.clickText('Data', '[role=dialog]')
      s.note('华东第一季度 120 改 200：' + await s.chartCell('120', '200'))
      await s.shot('dialog')
      await s.clickText('Apply', '[role=dialog]').catch(() => {})
      await s.clickText('Close', '[role=dialog]').catch(() => {}); await s.page.waitForTimeout(1000)
    } },
    { id: 'C09-02', page: 2, run: async s => {
      await s.page.mouse.dblclick(s.o.x + 400, s.o.y + 330); await s.page.waitForTimeout(1500)
      await s.clickText('Customize', '[role=dialog]')
      await s.clickText('Series', '[role=dialog]')
      s.note('系列面板：' + (await s.dialogTexts()).slice(0, 400))
      await s.clickText('访问量', '[role=dialog]').then(async () => { s.note('系列下拉：' + (await s.menuTexts()).join('/')); await s.clickText('注册量') }).catch(e => s.note(e.message))
      await s.clickText('Default color', '[role=dialog]').then(async () => s.note('注册量颜色改红：' + await s.swatch([220, 38, 38]))).catch(e => s.note(e.message))
      await s.clickText('Square', '[role=dialog]').catch(() => s.clickText('Circle', '[role=dialog]')).then(async () => { const o = await s.menuTexts(); s.note('标记选项：' + o.join('/')); const t = o.find(v => /Triangle|Diamond/.test(v)); if (t) { await s.clickText(t); s.note('标记改 ' + t) } }).catch(e => s.note(e.message))
      await s.shot('dialog')
      await s.clickText('Close', '[role=dialog]').catch(() => {}); await s.page.waitForTimeout(1000)
    } },
    { id: 'C09-03', page: 3, run: async s => {
      await s.page.mouse.dblclick(s.o.x + 400, s.o.y + 350); await s.page.waitForTimeout(1500)
      await s.clickText('Customize', '[role=dialog]'); await s.page.waitForTimeout(1200)
      await s.clickText('Pie', '[role=dialog]').catch(() => {}); await s.page.waitForTimeout(800)
      await s.page.locator('[role=dialog]').getByText('Outside', { exact: true }).last().click({ timeout: 5000 }).then(async () => { await s.page.waitForTimeout(500); const o = await s.menuTexts(); s.note('标签位置选项：' + o.join('/')); const t = o.find(v => /Inside/.test(v)); if (t) { await s.clickText(t); s.note('标签位置改 ' + t) } }).catch(e => s.note(e.message.split('\n')[0]))
      await s.shot('labels')
      await s.clickText('Data', '[role=dialog]')
      s.note('产品甲 42 改 50：' + await s.chartCell('42', '50'))
      await s.shot('dialog')
      await s.clickText('Apply', '[role=dialog]').catch(() => {})
      await s.clickText('Close', '[role=dialog]').catch(() => {}); await s.page.waitForTimeout(1000)
    } },
  ],
  'C10-域与引用': [
    { id: 'C10-02', page: 2, run: async s => {
      await s.click(453, 369); await s.page.keyboard.press('End'); await s.tab('Insert')
      s.note('Insert 选项卡与右键均无插入题注入口，题注编号是静态显示')
    } },
    { id: 'C10-03', page: 3, run: async s => {
      await s.click(300, 178); await s.tab('Insert')
      s.note('Insert 选项卡与右键均无交叉引用入口，也无更新域')
    } },
  ],
  'C11-脚注与尾注': [
    { id: 'C11-02', page: 3, run: async s => {
      await s.click(300, 930); await s.page.keyboard.press('End'); await s.page.keyboard.insertText('【脚注已改】'); await s.page.waitForTimeout(800)
      s.note('点击第一页脚注区续排的长脚注，在行尾输入“【脚注已改】”')
    } },
    { id: 'C11-03', page: 5, run: async s => {
      await s.click(300, 178); await s.tab('Insert')
      s.note('Insert 选项卡与右键均无插入尾注或尾注位置设置入口')
    } },
  ],
  'C12-审阅': [
    { id: 'C12-02', page: 2, run: async s => {
      await s.click(400, 178); await s.click(400, 178, { button: 'right' }); await s.page.waitForTimeout(500)
      s.note('格式修订已被直接接受、无修订标记；右键：' + (await s.menuTexts()).join('/') + '，无审阅选项卡')
      await s.page.keyboard.press('Escape')
    } },
    { id: 'C12-06', page: 6, run: async s => {
      await s.click(300, 199); await s.click(300, 199, { button: 'right' }); await s.page.waitForTimeout(500)
      s.note('多作者修订不显示、无作者区分；右键：' + (await s.menuTexts()).join('/') + '，无按作者接受入口')
      await s.page.keyboard.press('Escape')
    } },
  ],
  'C13-公式': [
    { id: 'C13-01', page: 1, run: async s => {
      s.note('E=mc² 的 m 改 M：' + await s.latex(175, 178, v => v.replace('m', 'M')))
    } },
    { id: 'C13-02', page: 2, run: async s => {
      s.note('显示公式 c² 改 d²：' + await s.latex(400, 199, v => v.replace(/c\}?\^/, m => m.replace('c', 'd'))))
      await s.click(697, 273); await s.page.keyboard.press('End')
      await s.page.keyboard.press('Backspace'); await s.page.keyboard.press('Backspace'); await s.page.keyboard.insertText('3)'); await s.page.waitForTimeout(600)
      s.note('公式编号 (2) 改 (3)（编号是普通文字）')
    } },
    { id: 'C13-03', page: 3, run: async s => {
      s.note('分子 x+1 改 x+2：' + await s.latex(383, 181, v => v.replace('x+1', 'x+2')))
      s.note('根式加次数：' + await s.latex(330, 221, v => v.replace('\\sqrt{x+y}', '\\sqrt[3]{x+y}')))
    } },
    { id: 'C13-04', page: 4, run: async s => {
      s.note('矩阵 −1 改 −5：' + await s.latex(400, 218, v => v.replace('-1', '-5')))
      await s.click(400, 282); await s.page.waitForTimeout(800)
      s.note('分段函数显示为纯文本，点击：' + (await s.page.locator('textarea:visible').count() ? '出现 LaTeX 框' : '无公式编辑框'))
    } },
    { id: 'C13-05', page: 5, run: async s => {
      s.note('积分（显示为纯文本）：' + await s.latex(393, 178, v => v.replace('0', '1')))
      await s.page.keyboard.press('Escape')
    } },
    { id: 'C13-06', page: 6, run: async s => {
      await s.click(250, 240); await s.page.waitForTimeout(600)
      await s.drag([250, 240], [400, 240])
      s.note('旧式公式对象被当作图片：可选中并拖动，双击只打开图片预览，无公式编辑')
    } },
  ],
  'C14-中文特殊排版': [
    { id: 'C14-01', page: 1, run: async s => {
      await s.click(250, 178); await s.click(250, 178, { button: 'right' }); await s.page.waitForTimeout(500)
      s.note('拼音与基础文字展开成同一行小字；右键：' + (await s.menuTexts()).join('/') + '，界面无拼音指南入口')
      await s.page.keyboard.press('Escape')
    } },
  ],
  'C15-控件与对象': [
    { id: 'C15-01', page: 1, run: async s => {
      await s.click(240, 178); await s.page.keyboard.press('End'); await s.page.keyboard.insertText('（改）'); await s.page.waitForTimeout(500)
      s.note('纯文本控件末尾输入“（改）”')
      await s.click(180, 246); await s.click(218, 246); await s.page.waitForTimeout(700)
      s.note('下拉列表选项：' + (await s.menuTexts()).join('/'))
      await s.clickText('选项三').catch(e => s.note(e.message))
      await s.click(200, 281); await s.click(274, 281); await s.page.waitForTimeout(700)
      await s.clickText('北区').catch(e => s.note(e.message))
      s.note('组合框选“北区”')
      await s.click(180, 314); await s.click(256, 314); await s.page.waitForTimeout(800)
      await s.shot('date')
      await s.clickText('20').catch(e => s.note('日期选择：' + e.message))
      s.note('日期控件选 20 日')
      await s.click(238, 349); await s.page.waitForTimeout(700)
      s.note('点击未选复选框')
    } },
  ],
}
for (const [stem, probes] of Object.entries(PLAN_ADDED)) PLAN[stem] = [...(PLAN[stem] ?? []), ...probes]

/**
 * Open, edit and export one document.
 * @param {import('@playwright/test').Browser} browser Browser.
 * @param {string} dateDir Results date directory.
 * @param {string} logDir Log directory.
 * @param {string} stem Document stem.
 * @returns {Promise<void>}
 */
async function runDoc(browser, dateDir, logDir, stem) {
  const dir = join(dateDir, 'univer', stem, 'edit')
  await mkdir(dir, { recursive: true })
  const pagesDir = join(dateDir, 'univer', stem, 'pages')
  const heights = []
  for (const f of (await readdir(pagesDir)).filter(f => f.endsWith('.png')).sort()) heights.push(await pngHeight(join(pagesDir, f)) / 1.5)
  const context = await browser.newContext({ viewport: { width: 1500, height: 1800 }, acceptDownloads: true })
  const page = await context.newPage()
  const s = new Session(page, stem, heights, dir)
  try {
    await page.goto(PAGE_URL, { waitUntil: 'networkidle', timeout: 90000 })
    await page.locator('input[type=file]').first().setInputFiles(join(DOCS, stem + '.docx'))
    await page.getByText('Import complete').waitFor({ timeout: 300000 })
    await page.getByRole('button', { name: 'Dismiss message' }).click().catch(() => {})
    await page.waitForTimeout(1500)
    const probes = [...PLAN[stem]].sort((a, b) => b.page - a.page)
    for (const p of probes) {
      s.probe = p.id
      console.log(`${stem} ${p.id} p${p.page}`)
      try {
        await s.closePanel()
        await page.locator('button[title="Start"]').click().catch(() => {})
        await s.goto(p.page)
        await s.shot('before')
        await p.run(s)
        await page.waitForTimeout(800)
        await s.shot('after')
      } catch (error) {
        s.note('ERROR ' + String(error.message).split('\n')[0].slice(0, 200))
        await s.shot('after').catch(() => {})
        await page.keyboard.press('Escape').catch(() => {})
      }
    }
    // Export once after all operations of this document, with the product's Download → DOCX.
    s.probe = 'export'
    try {
      await s.closePanel()
      await page.getByText('Close header & footer', { exact: true }).click({ timeout: 2000 }).catch(() => {})
      await page.getByRole('button', { name: 'Download' }).click()
      const [file] = await Promise.all([page.waitForEvent('download', { timeout: 120000 }), page.getByText('DOCX', { exact: true }).click()])
      await file.saveAs(join(dir, 'export-ops.docx'))
      s.note('ok')
    } catch (error) {
      s.note('ERROR ' + String(error.message).split('\n')[0].slice(0, 200))
    }
  } finally {
    await writeFile(join(logDir, stem + '.json'), JSON.stringify(s.log, null, 2) + '\n')
    await context.close()
  }
}

/**
 * Write the edit CSV from VERDICTS in catalog order.
 * @param {string} dateDir Results date directory.
 * @returns {Promise<void>}
 */
async function writeCsv(dateDir) {
  const ids = Object.values(PLAN).flat().map(p => p.id).sort()
  const quote = v => /[",\n]/.test(v) ? `"${v.replace(/"/g, '""')}"` : v
  const rows = ['探针,产品,编辑,说明']
  for (const id of ids) {
    const [grade, note] = VERDICTS[id] ?? ['', '']
    rows.push([id, 'univer', grade, note].map(quote).join(','))
  }
  await mkdir(join(dateDir, 'edit'), { recursive: true })
  await writeFile(join(dateDir, 'edit', 'univer.csv'), '﻿' + rows.join('\n') + '\n')
}

const args = process.argv.slice(2)
if (args[0] === '--csv') await writeCsv(resolve(args[1]))
else {
  const [repoArg, dateArg, logArg, ...stems] = args
  const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')
  const logDir = resolve(logArg ?? '.')
  await mkdir(logDir, { recursive: true })
  const browser = await chromium.launch({ headless: true })
  try {
    for (const stem of stems.length ? stems : Object.keys(PLAN)) await runDoc(browser, resolve(dateArg), logDir, stem)
  } finally {
    await browser.close()
  }
}
