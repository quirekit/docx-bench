// Edit-dimension test for OfficeCLI, an AI-agent command-line Office tool without a graphical editor.
// Its "interface" is its public command set: every probe op is carried out with officecli commands
// (set / add / remove / refresh, falling back to raw-set only where no dedicated property exists).
// Before/after evidence comes from OfficeCLI's own HTML preview, screenshotted headlessly with Playwright.
//
// node tools/edit/officecli.mjs <quirekit-repo> <results-date-dir> [probe-id-prefix...]
//   e.g. node tools/edit/officecli.mjs ~/develop/ai/quirekit results/2026-12-05
//
// Outputs (per protocol tools/edit/PROTOCOL.zh-CN.md):
//   <date>/officecli/<stem>/edit/<probe>-before.png, -after.png, export-ops.docx
//   <date>/edit/officecli.csv (UTF-8 BOM, LF): 探针,产品,编辑,说明
// Scratch copies and the command log live under the scratch directory below; originals are never touched.
import { createRequire } from 'node:module'
import { execFile } from 'node:child_process'
import { promisify } from 'node:util'
import { copyFile, mkdir, rm, writeFile } from 'node:fs/promises'
import { basename, join, resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const run = promisify(execFile)
const [repoArg, dateArg, ...only] = process.argv.slice(2)
const { chromium } = createRequire(join(resolve(repoArg), 'package.json'))('@playwright/test')

const BENCH = resolve(new URL('../..', import.meta.url).pathname)
const DOCS = join(BENCH, 'documents/probes/docx')
const OUT = resolve(dateArg)
const SCRATCH = '.work/edit/officecli'

/**
 * One probe: the commands that carry out its catalog op, how many preview pages to capture,
 * and the verdict reached after checking the before/after previews and the saved DOCX.
 * Op arguments may use placeholders: `$NEW` = path returned by the previous `add`,
 * `@p:<prefix>` = body paragraph whose text starts with <prefix>, `$TMP` = scratch directory.
 */
const PROBES = [
  // C01 字符格式
  { id: 'C01-01', file: 'C01-字符格式', ops: [
    ['set', '@p:宋体 + Times New Roman', '/r[4]', 'font.ea=黑体'],
    ['set', '@p:宋体 + Times New Roman', '/r[5]', 'font.latin=Arial'],
  ], verdict: '可编辑', note: 'set 段内 run 的 font.ea=黑体、font.latin=Arial，中西文字体分别改好' },
  { id: 'C01-02', file: 'C01-字符格式', ops: [
    ['set', '@p:五号 字号文字', '', 'size=12pt'],
    ['set', '@p:五号 字号文字', '', 'size=20pt'],
  ], verdict: '可编辑', note: 'set 段落 size=12pt（小四）再 size=20pt；size 不接受“小四”等中文字号名，只能写磅值' },
  { id: 'C01-03', file: 'C01-字符格式', ops: [
    ['set', '@p:单线：', '/r[2]', 'underline=wave', 'underline.color=#0070C0'],
    ['set', '@p:单线：', '/r[3]', 'underline=wave', 'underline.color=#0070C0'],
  ], verdict: '可编辑', note: 'set run 的 underline=wave 与 underline.color=#0070C0，单下划线改为蓝色波浪线' },
  { id: 'C01-04', file: 'C01-字符格式', ops: [
    ['set', '@p:双删除线：', '/r[1]', 'dstrike=true'],
    ['set', '@p:删除线：', '/r[2]', 'strike=false'],
    ['set', '@p:删除线：', '/r[3]', 'strike=false'],
  ], verdict: '可编辑', note: 'set run dstrike=true 给标签文字加双删除线，再 set strike=false 取消“删除线”一行的删除线' },
  { id: 'C01-05', file: 'C01-字符格式', ops: [
    ['set', '@p:水分子 H2O', '/r[7]', 'vertAlign=subscript'],
    ['set', '@p:水分子 H2O', '/r[1]', 'position=3pt'],
  ], verdict: '可编辑', note: 'set run vertAlign=subscript 把 m² 的上标改为下标，再 set position=3pt 把“水分子”提升 3 磅' },
  { id: 'C01-07', file: 'C01-字符格式', ops: [
    ['set', '@p:黄色突出显示：', '/r[2]', 'highlight=green'],
    ['set', '@p:黄色突出显示：', '/r[3]', 'highlight=green'],
    ['set', '@p:黄色突出显示：', '/r[1]', 'shading=clear;D9D9D9;auto'],
  ], verdict: '可编辑', note: 'set run highlight=green 把黄色突出显示改为绿色，set shading=clear;D9D9D9;auto 给标签文字加灰色字符底纹' },
  // C02 段落
  { id: 'C02-01', file: 'C02-段落', ops: [
    ['set', '@p:段落是版面排列的基本单位', '', 'align=distribute', { nth: 2 }],
  ], verdict: '可编辑', note: 'set 段落 align=distribute，居中段落改为分散对齐' },
  { id: 'C02-02', file: 'C02-段落', ops: [
    ['set', '@p:排版引擎先按可用宽度', '', 'firstLineChars=0', 'firstLineIndent=0', 'hangingChars=200', 'leftChars=400', { nth: 2 }],
  ], verdict: '可编辑', note: 'set 段落 firstLineChars=0、hangingChars=200 把首行缩进 2 字符改为悬挂 2 字符，leftChars=400 改左缩进；需自己同时清掉首行缩进两个属性' },
  { id: 'C02-03', file: 'C02-段落', ops: [
    ['set', '@p:段落是版面排列的基本单位', '', 'lineSpacing=20pt', 'lineRule=exact', { nth: 7 }],
    ['set', '@p:段落是版面排列的基本单位', '', 'lineSpacing=2x', 'lineRule=auto', { nth: 9 }],
  ], verdict: '可编辑', note: 'set 段落 lineSpacing=20pt lineRule=exact（1.5 倍→固定值 20 磅），lineSpacing=2x lineRule=auto（最小值→2 倍）' },
  { id: 'C02-04', file: 'C02-段落', ops: [
    ['set', '@p:段前 1 行、段后 0.5 行', '', 'spaceBeforeLines=0', 'spaceBefore=12pt', 'spaceAfterLines=0', 'spaceAfter=10pt'],
  ], verdict: '部分', note: 'set 段落 spaceBefore=12pt、spaceAfter=10pt 被原有以行为单位的值覆盖不生效；没有清除 beforeLines/afterLines 的命令，只能 set spaceBeforeLines/spaceAfterLines=0，自家预览随之按段前段后 0 排' },
  { id: 'C02-09', file: 'C02-段落', ops: [
    ['set', '/', '', 'charSpacingControl=doNotCompress'],
    ['set', '@p:使用Word 2016编辑DOCX文件共3次', '', 'autoSpaceDE=false', 'autoSpaceDN=false'],
  ], verdict: '可编辑', note: 'set / charSpacingControl=doNotCompress 关闭标点挤压，set 段落 autoSpaceDE/autoSpaceDN=false 关闭中西文与数字自动加空' },
  // C03 样式
  { id: 'C03-01', file: 'C03-样式', ops: [
    ['set', '/styles/21', '', 'font.ea=黑体'],
  ], verdict: '可编辑', note: 'set /styles/21（继承层级 2）font.ea=黑体，基于它的继承层级 3 随之变为黑体' },
  { id: 'C03-02', file: 'C03-样式', ops: [
    ['set', '/styles/a', '', 'size=12pt', 'spaceAfter=6pt'],
  ], verdict: '可编辑', note: 'set /styles/a（正文）size=12pt、spaceAfter=6pt，无样式段与显式正文段一起变化' },
  { id: 'C03-05', file: 'C03-样式', ops: [
    ['raw-set', '/document', '--xpath', "//w:p[@w14:paraId='06663ACE']/w:r/w:rPr", '--action', 'remove'],
  ], verdict: '部分', note: '没有“清除格式”命令，color/size 也不能置空（color=auto 只是另写一个覆盖值）；只能改源码：raw-set 删除该段各 run 的 w:rPr 后恢复为标题 1 样式' },
  // C04 编号与列表
  { id: 'C04-01', file: 'C04-编号与列表', ops: [
    ['add', '/body', '--type', 'paragraph', '--after', '@p:1.1 适用范围|适用范围', '--prop', 'text=新插入的条目', '--prop', 'numId=1', '--prop', 'numLevel=1'],
    ['set', '$NEW', '', 'numLevel=2'],
  ], verdict: '可编辑', note: 'add paragraph --after 1.1 并带 numId=1 numLevel=1 插入一项（成为 1.2），再 set numLevel=2 降级为 1.1.1，后续编号顺延' },
  { id: 'C04-02', file: 'C04-编号与列表', ops: [
    ['set', '/numbering/abstractNum[@id=1]/level[0]', '', 'lvlText=第%1、', 'start=3'],
  ], verdict: '可编辑', note: 'set /numbering/abstractNum[@id=1]/level[0] lvlText=第%1、 start=3，一级编号改为“第三、”起' },
  { id: 'C04-03', file: 'C04-编号与列表', ops: [
    ['set', '@p:标题之间的正文段落不参与编号', '', 'style=2'],
  ], verdict: '可编辑', note: 'set 段落 style=2（标题 2），段落自动获得链接到标题样式的编号 1.3' },
  { id: 'C04-04', file: 'C04-编号与列表', ops: [
    ['add', '/numbering', '--type', 'num', '--prop', 'abstractNumId=3', '--prop', 'startOverride.0=1'],
    ['set', '@p:继续编号：应为 4', '', 'numId=$NUMID'],
    ['set', '@p:继续编号：应为 5', '', 'numId=$NUMID'],
  ], verdict: '可编辑', note: 'add /numbering --type num（abstractNumId=3、startOverride.0=1）新建列表实例，再 set 两项 numId 指向它，由继续编号改为从 1 重新开始' },
  { id: 'C04-06', file: 'C04-编号与列表', ops: [
    ['set', '/numbering/abstractNum[@id=5]/level[0]', '', 'lvlText=■', 'font=宋体'],
  ], verdict: '可编辑', note: 'set /numbering/abstractNum[@id=5]/level[0] lvlText=■ font=宋体，项目符号改为方块；没有图片项目符号的属性' },
  // C05 页面与分节
  { id: 'C05-01', file: 'C05-页面与分节', pages: 3, ops: [
    ['set', '/section[2]', '', 'orientation=portrait', 'pageWidth=21cm', 'pageHeight=29.7cm'],
    ['set', '/section[3]', '', 'pageWidth=21cm', 'pageHeight=29.7cm'],
  ], verdict: '可编辑', note: 'set /section[2] orientation=portrait 并互换宽高把横向节改为纵向，set /section[3] pageWidth/pageHeight 把 B5 改为 A4；方向与纸张要自己同时给宽高' },
  { id: 'C05-02', file: 'C05-页面与分节', ops: [
    ['set', '/section[4]', '', 'marginTop=3cm', 'marginLeft=3.2cm', 'marginGutter=1.5cm'],
    ['set', '/', '', 'gutterAtTop=true'],
  ], verdict: '可编辑', note: 'set /section[4] marginTop/marginLeft/marginGutter 改页边距与装订线宽度，set / gutterAtTop=true 把装订线位置改到上方' },
  { id: 'C05-03', file: 'C05-页面与分节', pages: 3, ops: [
    ['set', '/section[5]', '', 'type=continuous'],
    ['add', '/body', '--type', 'section', '--after', '@p:第 3 节：', '--prop', 'type=oddPage'],
  ], verdict: '可编辑', note: 'set /section[5] type=continuous 把第 1 节的下一页分节符改为连续，add --type section --prop type=oddPage 在第 3 节后新插入奇数页分节符' },
  // C06 页眉页脚与页码
  { id: 'C06-01', file: 'C06-页眉页脚与页码', pages: 2, ops: [
    ['set', '/header[17]/p[@paraId=6D6C9408]/r[2]', '', 'text=首页页眉（已修改）'],
    ['set', '/section[1]', '', 'titlePage=false'],
  ], verdict: '可编辑', note: 'set /header[17] 的 run text 修改首页页眉，再 set /section[1] titlePage=false 关闭首页不同，首页改显示非首页页眉' },
  { id: 'C06-02', file: 'C06-页眉页脚与页码', pages: 2, ops: [
    ['set', '/footer[5]/p[@paraId=43303C39]/r[1]', '', 'text=奇数页页脚（已修改）'],
    ['set', '/footer[12]/p[@paraId=0F85E63A]/r[1]', '', 'text=偶数页页脚（已修改）'],
  ], verdict: '可编辑', note: 'set /footer[5]（奇数页）与 /footer[12]（偶数页）中文字 run 的 text，页码域保留' },
  { id: 'C06-04', file: 'C06-页眉页脚与页码', pages: 4, ops: [
    ['set', '/section[5]', '', 'pageNumFmt=decimal'],
    ['set', '/section[6]', '', 'pageStart=5'],
  ], verdict: '可编辑', note: 'set /section[5] pageNumFmt=decimal 把罗马数字页码改为阿拉伯数字，set /section[6] pageStart=5 修改起始页码' },
  { id: 'C06-05', file: 'C06-页眉页脚与页码', ops: [
    ['add', '/footer[16]', '--type', 'paragraph', '--prop', 'text=第 ', '--prop', 'align=center'],
    ['add', '$NEW', '--type', 'field', '--prop', 'fieldType=page'],
    ['add', '$PARA', '--type', 'run', '--prop', 'text= 页 共 '],
    ['add', '$PARA', '--type', 'field', '--prop', 'fieldType=numpages'],
    ['add', '$PARA', '--type', 'run', '--prop', 'text= 页'],
  ], verdict: '可编辑', note: 'add 页脚段落，再 add --type field fieldType=page / numpages 与文字 run，拼出“第 X 页 共 Y 页”' },
  // C07 表格
  { id: 'C07-01', file: 'C07-表格', ops: [
    ['set', '/body/tbl[1]/tr[2]/tc[2]', '', 'colspan=1'],
    ['set', '/body/tbl[1]/tr[5]/tc[2]', '', 'colspan=2'],
  ], verdict: '部分', note: 'set 单元格 colspan=1 拆分“横向合并 2 列”（补出空单元格），set colspan=2 合并 B5 与 C5；合并时直接丢弃被并单元格的文字“C5”，Word 会保留' },
  { id: 'C07-02', file: 'C07-表格', pages: 2, ops: [
    ['add', '/body/tbl[2]', '--type', 'row', '--after', '/body/tbl[2]/tr[2]', '--prop', 'cols=3'],
    ['set', '/body/tbl[2]/tr[3]/tc[1]', '', 'text=新插入行'],
    ['set', '/body/tbl[2]/tr[1]', '', 'header=false'],
    ['set', '/body/tbl[2]/tr[2]', '', 'header=false'],
  ], verdict: '可编辑', note: 'add --type row --after 标题行插入一行，set tr header=false 关闭两行的“重复标题行”（header=true 可再打开）' },
  { id: 'C07-07', file: 'C07-表格', ops: [
    ['set', '/body/tbl[8]/tr[1]/tc[2]', '', 'width=4200'],
    ['set', '/body/tbl[8]/tr[1]/tc[3]', '', 'width=3626'],
    ['set', '/body/tbl[8]/tr[2]/tc[2]', '', 'width=4200'],
    ['set', '/body/tbl[8]/tr[2]/tc[3]', '', 'width=3626'],
    ['set', '/body/tbl[8]', '', 'layout=autofit', 'width=0'],
  ], verdict: '部分', note: 'set 各单元格 width 改列宽（tblGrid 随之同步），set 表格 layout=autofit 切换为根据内容调整；表格宽度不接受 auto，只能写 width=0，列宽仍按原值' },
  { id: 'C07-09', file: 'C07-表格', ops: [
    ['set', '/body/tbl[13]/tr[1]/tc[3]', '', 'border.all=double;12;C00000', 'fill=C6E0B4'],
  ], verdict: '可编辑', note: 'set 单元格 border.all=double;12;C00000 与 fill=C6E0B4，改单元格边框与底纹' },
  // C08 图片与绘图
  { id: 'C08-01', file: 'C08-图片与绘图', ops: [
    ['set', '@pic:居中大图', '', 'width=8cm', 'height=6cm'],
    ['get', '@pic:紧密型', '--save', '$TMP/replace.png'],
    ['set', '@pic:居中大图', '', 'src=$TMP/replace.png'],
  ], verdict: '受损', note: 'set picture width/height 缩放成功；set src 替换图片时删除了被另外 5 张图片共用的关系 rId4，行内小图与四周型、上下型等浮动图片全部丢图，validate 报 rId4 不存在' },
  { id: 'C08-02', file: 'C08-图片与绘图', ops: [
    ['set', '@pic:四周型', '', 'wrap=topandbottom'],
    ['set', '@pic:四周型', '', 'hPosition=6cm'],
  ], verdict: '受损', note: 'set picture wrap=topandbottom 改为上下型可用；set hPosition=6cm 移动图片时未去掉原有 hAlign，positionH 里同时写出 align 与 posOffset，违反架构（validate 报错），hAlign 又不能 set' },
  // C10 域与引用
  { id: 'C10-01', file: 'C10-域与引用', ops: [
    ['add', '/body', '--type', 'paragraph', '--after', '@p:三级标题在目录中缩进两级', '--prop', 'text=新增标题', '--prop', 'style=2'],
    ['refresh'],
  ], verdict: '部分', note: 'add paragraph style=2 新增二级标题，refresh（macOS 无 Word，走 HTML 后备）重建目录后出现新条目；但重建的目录丢失标题编号、点状前导符与页码' },
  { id: 'C10-04', file: 'C10-域与引用', ops: [
    ['set', '@p:外部超链接：', '/hyperlink[1]', 'url=https://example.net/new', 'text=https://example.net/new'],
    ['add', '@p:超链接与书签需要在导出后', '--type', 'bookmark', '--prop', 'name=新增书签', '--prop', 'text=【新增书签】'],
    ['add', '@p:这里有一个空书签', '--type', 'hyperlink', '--prop', 'anchor=新增书签', '--prop', 'text=跳到新增书签'],
  ], verdict: '可编辑', note: 'set hyperlink url 修改外链地址，add --type bookmark 新增书签，add --type hyperlink anchor=新增书签 链到它' },
  // C11 脚注与尾注
  { id: 'C11-01', file: 'C11-脚注与尾注', ops: [
    ['add', '@p:第一页的第一处引用', '--type', 'footnote', '--prop', 'text=新增脚注。'],
    ['set', '/section[1]', '', 'footnotePr.numFmt=lowerRoman'],
  ], verdict: '可编辑', note: 'add --type footnote 新增脚注（引用标记加在段末），set /section[1] footnotePr.numFmt=lowerRoman 修改脚注编号格式（自家 HTML 预览不按编号格式显示，已在导出 XML 核对 w:numFmt=lowerRoman）' },
  // C12 审阅
  { id: 'C12-01', file: 'C12-审阅', ops: [
    ['set', '/revision[@id=1]', '', 'revision.action=accept'],
    ['set', '/revision[@id=3]', '', 'revision.action=reject'],
  ], verdict: '可编辑', note: 'set /revision[@id=1] revision.action=accept 接受插入“周四”，set /revision[@id=3] revision.action=reject 拒绝删除“两天”' },
  { id: 'C12-05', file: 'C12-审阅', ops: [
    ['add', '@p:第一条批注有一条回复', '--type', 'comment', '--prop', 'parentId=32', '--prop', 'text=回复：已确认数据来源。', '--prop', 'author=测评者'],
    ['set', '/comments/comment[@commentId=32]', '', 'done=true'],
  ], verdict: '可编辑', note: 'add --type comment parentId=32 回复第一条批注，set comment done=true 标为已解决' },
]

/**
 * Probes added when the common (weight 3) set grew from 37 to 74. Same conventions as PROBES;
 * an op ['snap', '<tag>'] saves an intermediate preview as <probe>-<tag>.png.
 */
const ADDED = [
  // C01 字符格式
  { id: 'C01-06', file: 'C01-字符格式', ops: [
    ['set', '@p:加宽 3 磅：', '/r[4]', 'charSpacing=-1pt'],
    ['set', '@p:加宽 3 磅：', '/r[5]', 'charSpacing=-1pt'],
    ['set', '@p:缩放 200%：', '/r[4]', 'w=150'],
    ['set', '@p:缩放 200%：', '/r[5]', 'w=150'],
  ], verdict: '可编辑', note: 'set run charSpacing=-1pt 把加宽 3 磅改为紧缩 1 磅，set run w=150 把缩放 200% 改为 150%；w 未列在 help 中，按 rPr 元素名直接写入 w:w（自家 HTML 预览不显示缩放，已在导出 XML 核对 w:w=150）' },
  { id: 'C01-09', file: 'C01-字符格式', ops: [
    ['set', '@p:着重号（逗号）：', '/r[1]', 'em=dot'],
  ], verdict: '可编辑', note: 'set run em=dot 给“着重号（逗号）：”标签文字加点式着重号' },
  // C02 段落
  { id: 'C02-05', file: 'C02-段落', ops: [
    ['remove', '/body/p[@paraId=060A8FB5]/tab[1]'],
    ['add', '/body/p[@paraId=060A8FB5]', '--type', 'tab', '--prop', 'pos=6800', '--prop', 'val=decimal', '--prop', 'leader=dot'],
  ], verdict: '可编辑', note: 'remove /body/p/tab[1] 删除原小数点对齐制表位，add --type tab pos=6800 val=decimal leader=dot 新增带点状前导符的小数点对齐制表位' },
  { id: 'C02-06', file: 'C02-段落', ops: [
    ['set', '@p:红色边框段落。', '', 'pbdr.top=double;6;0070C0', 'pbdr.bottom=double;6;0070C0', 'pbdr.left=double;6;0070C0', 'pbdr.right=double;6;0070C0', 'fill=DEEAF6'],
  ], verdict: '可编辑', note: 'set 段落 pbdr.top/bottom/left/right=double;6;0070C0 把红色单线边框改为蓝色双线，fill=DEEAF6 改底纹；未写 SPACE 段时边框与文字间距归零，需自己带上' },
  { id: 'C02-07', file: 'C02-段落', pages: 5, ops: [
    ['set', '@p:【与下段同页】', '', 'keepNext=false'],
    ['set', '@p:【段中不分页】', '', 'keepLines=false'],
    ['set', '@p:填充行 05', '', 'pageBreakBefore=true'],
  ], verdict: '可编辑', note: 'set 段落 keepNext=false 关闭“与下段同页”、keepLines=false 关闭“段中不分页”（=true 可再打开），pageBreakBefore=true 给“填充行 05”加段前分页' },
  { id: 'C02-10', file: 'C02-段落', ops: [
    ['set', '@p:大纲 2 级：适用范围', '', 'outlineLvl=0'],
  ], verdict: '可编辑', note: 'set 段落 outlineLvl=0 把“适用范围”从大纲 2 级改为 1 级（自家预览没有导航窗格，已在导出 XML 核对 w:outlineLvl=0）' },
  // C04 编号与列表
  { id: 'C04-05', file: 'C04-编号与列表', ops: [
    ['set', '/numbering/abstractNum[@id=4]/level[1]', '', 'isLgl=false'],
  ], verdict: '可编辑', note: 'set /numbering/abstractNum[@id=4]/level[1] isLgl=false 关闭第二级正规形式编号，引用的第一级随之显示为“一.1”' },
  // C05 页面与分节
  { id: 'C05-04', file: 'C05-页面与分节', pages: 2, ops: [
    // C05-03 inserts a section break earlier in the file, so the two-column section is now the 11th.
    ['set', '/section[11]', '', 'columns=3'],
    ['set', '/section[11]', '', 'sep=false'],
    ['add', '@p:【两栏】', '--type', 'pagebreak', '--prop', 'type=column'],
  ], verdict: '可编辑', note: 'set /section[11] columns=3 把两栏改为三栏，set sep=false 关闭分隔线（sep 未列在 help 中，columns.separator 只读），add --type pagebreak type=column 在两栏段末插入分栏符' },
  { id: 'C05-05', file: 'C05-页面与分节', ops: [], verdict: '不可用', note: '自家 HTML 预览不显示文档网格（显示维度为缺失），打开确认后未做修改；节上也没有每行字数、每页行数属性，只有文档级 docGrid.linePitch/charSpace' },
  { id: 'C05-09', file: 'C05-页面与分节', pages: 2, ops: [
    ['set', '/watermark', '', 'text=保密资料'],
    ['raw-set', '/header[1]', '--xpath', '//w:r[w:pict]', '--action', 'remove'],
  ], verdict: '部分', note: 'set /watermark text=保密资料 改好文字水印；remove /watermark 会把文字水印与图片水印一起删除，图片水印没有单独路径，只能改源码：raw-set /header[1] 删除含 w:pict 的 run' },
  // C06 页眉页脚与页码
  { id: 'C06-03', file: 'C06-页眉页脚与页码', pages: 3, ops: [
    ['add', '/section[4]', '--type', 'header', '--prop', 'type=default', '--prop', 'text=C06-03 第二节页眉（已断开链接并修改）'],
    ['snap', 'unlinked'],
    ['remove', '$NEW'],
  ], verdict: '可编辑', note: 'add /section[4] --type header type=default 断开第二节页眉链接并写入新文字（中间截图 unlinked），再 remove 该页眉恢复“链接到前一节”' },
  { id: 'C06-06', file: 'C06-页眉页脚与页码', pages: 2, ops: [
    ['set', '/header[6]/p[@paraId=51E2B438]/r[1]', '', 'hPosition=15cm', 'vPosition=1.2cm'],
    ['set', '/header[6]/tbl[1]/tr[2]/tc[2]', '', 'text=内部'],
  ], verdict: '可编辑', note: 'set 页眉浮动图片 hPosition=15cm、vPosition=1.2cm 移动图片，set /header[6]/tbl[1]/tr[2]/tc[2] text=内部 修改页眉表格单元格文字' },
  { id: 'C06-07', file: 'C06-页眉页脚与页码', pages: 2, ops: [
    ['set', '/header[9]/p[@paraId=094C6D0B]', '', 'pbdr.bottom=single;12;C00000'],
    ['set', '/section[9]', '', 'marginHeader=1.5cm'],
  ], verdict: '可编辑', note: 'set 页眉段落 pbdr.bottom=single;12;C00000 把深蓝双线下边框改为红色单线，set /section[9] marginHeader=1.5cm 修改页眉距边界' },
  // C07 表格
  { id: 'C07-05', file: 'C07-表格', ops: [
    ['set', '/body/tbl[5]/tr[1]/tc[1]/p[1]/r[1]', '', 'text=月份'],
    ['set', '/body/tbl[5]/tr[1]/tc[1]', '', 'border.tl2br=none'],
  ], verdict: '可编辑', note: 'set 斜线表头单元格内 run text 把“季度”改为“月份”，set 单元格 border.tl2br=none 删除左上斜线' },
  { id: 'C07-06', file: 'C07-表格', ops: [
    ['set', '/body/tbl[6]/tr[2]/tc[2]', '', 'padding.top=200', 'padding.left=400', 'valign=bottom', 'textDirection=tbrl'],
  ], verdict: '可编辑', note: 'set 单元格 padding.top=200、padding.left=400 改边距，valign=bottom 改垂直对齐，textDirection=tbrl 改文字方向' },
  { id: 'C07-10', file: 'C07-表格', ops: [
    ['set', '/body/tbl[15]', '', 'align=right'],
    // Each row carries its own w:jc=center, which wins over the table alignment.
    ['set', '/body/tbl[15]/tr[1]', '', 'rowAlign=right'],
    ['set', '/body/tbl[15]/tr[2]', '', 'rowAlign=right'],
    ['set', '/body/tbl[14]', '', 'indent=1200'],
  ], verdict: '部分', note: 'set 表格 align=right 只改 tblPr，各行自带的 w:jc=center 仍然生效，需逐行 set tr rowAlign=right（help 中未列为可设）才真正右对齐；set 表格 indent=1200 修改左缩进' },
  { id: 'C07-11', file: 'C07-表格', ops: [
    ['add', '/body/tbl[18]', '--type', 'column', '--prop', 'text=新列', '--prop', 'width=1000'],
    ['remove', '/body/tbl[18]/tr[2]/tc[2]'],
  ], verdict: '部分', note: 'remove tc 删除第 2 行一个单元格可用；add --type column 只能在末尾追加列（中间插入因跨列单元格被拒），带 gridAfter 的第 2、5 行新单元格放在后空格之前，列位置错乱且宽度不一' },
  // C08 图片与绘图
  { id: 'C08-05', file: 'C08-图片与绘图', ops: [
    ['set', '/body/textbox[6]', '', 'fill=C00000', 'line.style=dash', 'line.color=000000'],
    ['add', '/body/textbox[6]/p[1]', '--type', 'run', '--prop', 'text=（已输入）'],
    ['set', '/body/shape[1]', '', 'fill=FFC000', 'line.style=dash'],
  ], verdict: '部分', note: '有文本的矩形经 /body/textbox[6] set fill/line.style/line.color 改填充与虚线、add run 输入文字；五角星（/body/shape[1]）可改填充与线型，但无文本的形状 add 文字会写出违反架构的 w:p（validate 报错），无法在其中输入文字' },
  { id: 'C08-08', file: 'C08-图片与绘图', ops: [
    ['add', '/body/textbox[14]/p[1]', '--type', 'run', '--prop', 'text=【新输入的文字】'],
    ['set', '/body/textbox[14]', '', 'line.color=C00000', 'line.style=dash', 'line.width=1.5pt'],
  ], verdict: '可编辑', note: 'add run 在浮动文本框（/body/textbox[14]）中输入文字，set line.color/line.style/line.width 改为红色 1.5 磅虚线边框' },
  { id: 'C08-12', file: 'C08-图片与绘图', ops: [], verdict: '不可用', note: '自家 HTML 预览不渲染 VML 形状（显示维度为缺失），打开确认后未做修改；VML 形状只能经通用路径读取，没有填充色等属性' },
  // C09 图表
  { id: 'C09-01', file: 'C09-图表', ops: [
    ['set', '/chart[1]/series[1]', '', 'values=150,135,150,170'],
    ['set', '/chart[1]', '', 'title=各地区季度销售额（万元，已修改）', 'title.bold=false'],
  ], verdict: '可编辑', note: 'set /chart[1]/series[1] values= 修改数据，缓存与内嵌工作簿一起更新、柱形随之变化；set /chart[1] title= 改标题，但会把标题改成加粗，需同时 title.bold=false 才保持原样' },
  { id: 'C09-02', file: 'C09-图表', ops: [
    ['set', '/chart[3]/series[1]', '', 'color=C00000', 'marker=diamond', 'markerColor=C00000', 'markerSize=8'],
  ], verdict: '可编辑', note: 'set /chart[3]/series[1] color=C00000、marker=diamond、markerColor、markerSize=8 修改折线颜色与数据标记' },
  { id: 'C09-03', file: 'C09-图表', ops: [
    ['set', '/chart[5]/series[1]', '', 'values=50,26,18,14'],
    ['set', '/chart[5]', '', 'dataLabels=category,value'],
    ['set', '/chart[5]', '', 'labelPos=inEnd', 'labelfont=12:C00000'],
  ], verdict: '部分', note: 'set series values= 修改扇区值（工作簿同步）；set /chart[5] labelPos=inEnd、labelfont=12:C00000 能改标签位置与字体，但 set dataLabels=category,value 只写到图表组级，被系列自带的“类别：百分比”覆盖，标签内容改不了，系列级 dataLabels 不支持' },
  // C10 域与引用
  { id: 'C10-02', file: 'C10-域与引用', ops: [
    ['add', '/body', '--type', 'paragraph', '--after', '@p:判定：图 1-1、表 2-3', '--prop', 'text=图 ', '--prop', 'style=a3', '--prop', 'align=center'],
    ['add', '$PARA', '--type', 'field', '--prop', 'fieldType=styleref', '--prop', 'name=1', '--prop', 'instruction= STYLEREF 1 \\s '],
    ['add', '$PARA', '--type', 'run', '--prop', 'text=-'],
    ['add', '$PARA', '--type', 'field', '--prop', 'fieldType=seq', '--prop', 'name=图', '--prop', 'instruction= SEQ 图 \\* ARABIC \\s 1 '],
    ['add', '$PARA', '--type', 'run', '--prop', 'text= 新增示意图'],
    ['refresh'],
  ], verdict: '部分', note: 'add paragraph style=a3 后用 add --type field styleref/seq 拼出新题注“图 X-Y”；refresh（无 Word 走 HTML 后备）不计算 SEQ/STYLEREF，新题注显示“«1»-1”，原“图 1-1”未顺延为 1-2' },
  { id: 'C10-03', file: 'C10-域与引用', ops: [
    ['add', '@p:所有引用均为 REF', '--type', 'field', '--prop', 'fieldType=ref', '--prop', 'name=_Ref190000101', '--prop', 'hyperlink=true'],
    ['set', '@p:范围', '/r[1]', 'text=适用范围', { nth: 2 }],
    ['refresh'],
  ], verdict: '部分', note: 'add --type field fieldType=ref name=_Ref190000101 hyperlink=true 插入交叉引用，但结果只是占位“«_Ref190000101»”；改被引标题为“适用范围”后 refresh 不更新任何 REF 结果，原引用仍为“范围”' },
  // C11 脚注与尾注
  { id: 'C11-02', file: 'C11-脚注与尾注', pages: 2, ops: [
    ['set', '/footnote[@footnoteId=7]/p[1]/r[3]', '', 'text=【已修改】这是一条很长的脚注，用来验证脚注在本页放不下时会续排到下一页。'],
  ], verdict: '可编辑', note: 'set /footnote[@footnoteId=7]/p[1]/r[3] text= 修改长脚注首段文字，续排的后两段保留；直接 set 脚注 text 会清空后两段，需改 run' },
  { id: 'C11-03', file: 'C11-脚注与尾注', ops: [
    ['add', '@p:第一处尾注引用', '--type', 'endnote', '--prop', 'text=新增尾注。'],
    ['set', '/section[3]', '', 'endnotePr.pos=sectEnd'],
  ], verdict: '部分', note: 'add --type endnote 在段末新增尾注；尾注位置只能 set /section[3] endnotePr.pos=sectEnd 写到节属性，Word 读取的文档级尾注位置（settings）没有对应属性，只能 raw-set' },
  // C12 审阅
  { id: 'C12-02', file: 'C12-审阅', ops: [
    ['set', '/revision[@id=8]', '', 'revision.action=accept'],
  ], verdict: '可编辑', note: 'set /revision[@id=8] revision.action=accept 接受“这几个字改为加粗”的格式修订' },
  { id: 'C12-06', file: 'C12-审阅', ops: [
    ['set', '/revision[@author=审阅者丙]', '', 'revision.action=accept'],
  ], verdict: '可编辑', note: 'set \'/revision[@author=审阅者丙]\' revision.action=accept 只接受审阅者丙的修订，其他作者的修订保留；移动修订接受后残留一个无结束标记的 moveToRangeStart' },
  // C13 公式
  { id: 'C13-01', file: 'C13-公式', ops: [
    ['set', '/body/p[@paraId=068032E3]/oMath[1]', '', 'formula=E=mv^2'],
  ], verdict: '可编辑', note: 'set 行内公式 formula=E=mv^2，整式用 LaTeX 重写，把 c 改为 v' },
  { id: 'C13-02', file: 'C13-公式', ops: [
    ['set', '/body/oMathPara[1]', '', 'formula=a^2+b^2=d^2'],
    ['set', '/body/p[@paraId=37D3D7E1]/r[2]', '', 'text=(3)'],
  ], verdict: '可编辑', note: 'set /body/oMathPara[1] formula=a^2+b^2=d^2 修改显示公式，set 编号 run text=(3) 修改公式编号（制表符保留）' },
  { id: 'C13-03', file: 'C13-公式', ops: [
    ['set', '/body/oMathPara[2]', '', 'formula=\\frac{x+2}{x-1}+\\frac{\\frac{1}{2}}{3}'],
    ['set', '/body/oMathPara[3]', '', 'formula=\\sqrt[4]{x+y}+\\sqrt[3]{27}=\\sqrt{a^2+b^2}'],
  ], verdict: '可编辑', note: 'set formula 重写：分式分子 x+1 改为 x+2，\\sqrt[4]{x+y} 给根式加次数 4' },
  { id: 'C13-04', file: 'C13-公式', ops: [
    ['set', '/body/oMathPara[5]', '', 'formula=A=\\begin{bmatrix}1 & 5 & 2 \\\\ -1 & 3 & 1 \\\\ 4 & 2 & 0\\end{bmatrix}'],
    ['set', '/body/oMathPara[6]', '', 'formula=f(x)=\\left\\{\\begin{aligned}x,&x>0 \\\\ 0,&x=0 \\\\ -x,&x<0\\end{aligned}\\right.'],
  ], verdict: '可编辑', note: 'set formula 重写矩阵把 0 改为 5，分段函数加一行“0, x=0”；分段函数由方程组（eqArr）改写成矩阵结构，显示一致' },
  { id: 'C13-05', file: 'C13-公式', ops: [
    ['set', '/body/oMathPara[7]', '', 'formula=\\int_1^2 x^2dx=\\frac{7}{3}'],
  ], verdict: '可编辑', note: 'set formula=\\int_1^2 x^2dx=\\frac{7}{3} 修改积分上下限' },
  { id: 'C13-06', file: 'C13-公式', ops: [
    ['move', '/body/p[@paraId=75E003E5]/r[2]', '--after', '/body/p[@paraId=75E003E5]/r[5]'],
  ], verdict: '部分', note: '旧式公式对象只作为普通 run 暴露（query ole 无结果），move 能把它移到“x²+y²=r²”之后；没有编辑对象内容的入口' },
  // C14 中文特殊排版
  { id: 'C14-01', file: 'C14-中文特殊排版', ops: [
    ['set', '/body/p[@paraId=0574F167]/r[1]/ruby[1]/rt[1]/r[2]', '', 'text=ǐ'],
    ['set', '/body/p[@paraId=0574F167]/r[1]/ruby[1]/rubyPr[1]/hps[1]', '', 'val=14'],
    ['set', '/body/p[@paraId=0574F167]/r[1]/ruby[1]/rt[1]/r[1]', '', 'size=7pt'],
    ['set', '/body/p[@paraId=0574F167]/r[1]/ruby[1]/rt[1]/r[2]', '', 'size=7pt'],
    ['set', '/body/p[@paraId=0574F167]/r[1]/ruby[1]/rt[1]/r[3]', '', 'size=7pt'],
  ], verdict: '部分', note: '经通用路径 set .../ruby[1]/rt[1]/r[2] text=ǐ 改拼音文字、各 rt run size=7pt 改拼音字号；拼音指南属性 rubyPr/hps 设置报成功但未写入，ruby 在 help 中不是元素' },
  // C15 控件与对象
  { id: 'C15-01', file: 'C15-控件与对象', ops: [
    ['set', '/body/p[@paraId=0B02E839]/sdt[@sdtId=41000001]', '', 'text=已输入的纯文本'],
    ['set', '/body/p[@paraId=7DF0EF53]/sdt[@sdtId=41000003]', '', 'text=选项三'],
    ['set', '/body/p[@paraId=4ED2FD94]/sdt[@sdtId=41000005]', '', 'date.fullDate=2026-04-01T00:00:00Z', 'text=2026年4月1日'],
    ['set', '/body/p[@paraId=0F56FE2C]/sdt[@sdtId=41000007]', '', 'checked=true'],
  ], verdict: '可编辑', note: 'set sdt text 在纯文本控件中输入，text=选项三 选下拉项，date.fullDate 与 text 一起设日期（只设 fullDate 显示文字不变），checked=true 勾选复选框（☐→☒）' },
]
PROBES.push(...ADDED)
PROBES.sort((a, b) => a.id.localeCompare(b.id))

/**
 * Run one officecli command.
 * @param {string[]} args Command arguments.
 * @returns {Promise<{code: number, out: string}>} Exit code and combined output.
 */
async function officecli(args) {
  try {
    const { stdout, stderr } = await run('officecli', args, { timeout: 300000, maxBuffer: 64 << 20 })
    return { code: 0, out: (stdout + stderr).trim() }
  } catch (error) {
    return { code: error.code ?? 1, out: String((error.stdout ?? '') + (error.stderr ?? '') || error.message).trim() }
  }
}

/**
 * Find a body-level paragraph (or picture) path by its text prefix, through officecli's own query.
 * @param {string} docx Working copy.
 * @param {string} spec `@p:<prefix>[|<alt>]` or `@pic:<name>`.
 * @param {object} opts Lookup options: nth (1-based match index).
 * @returns {Promise<string>} DOM path.
 */
async function locate(docx, spec, opts = {}) {
  const pic = spec.startsWith('@pic:')
  const key = spec.slice(pic ? 5 : 3)
  const res = await officecli(['query', docx, pic ? 'picture' : 'p', '--json'])
  const rows = JSON.parse(res.out).data.results
  if (pic) {
    const hit = rows.find(r => r.text === key || r.format?.name === key)
    if (!hit) throw new Error(`picture not found: ${key}`)
    return hit.path
  }
  const prefixes = key.split('|')
  const hits = rows.filter(r => /^\/body\/p\[/.test(r.path) && prefixes.some(k => (r.text ?? '').startsWith(k)))
  const hit = hits[(opts.nth ?? 1) - 1]
  if (!hit) throw new Error(`paragraph not found: ${key}`)
  return hit.path
}

/**
 * Turn one PROBES op into officecli argv, resolving placeholders against the working copy.
 * set ops are written as ['set', target, suffix, ...props]; other verbs pass through.
 * @param {string} docx Working copy.
 * @param {any[]} op Op tuple.
 * @param {object} state Placeholder state: last added path, its paragraph, new num id.
 * @returns {Promise<string[]>} argv.
 */
async function buildArgs(docx, op, state) {
  const opts = typeof op.at(-1) === 'object' ? op.at(-1) : {}
  const parts = (typeof op.at(-1) === 'object' ? op.slice(0, -1) : op).map(a =>
    a.replaceAll('$TMP', SCRATCH).replaceAll('$NUMID', state.numId ?? '').replace(/^\$NEW$/, state.last ?? '').replace(/^\$PARA$/, state.para ?? ''))
  const resolveTarget = async t => (t.startsWith('@') ? locate(docx, t, opts) : t)
  const [verb] = parts
  if (verb === 'set') {
    const target = (await resolveTarget(parts[1])) + parts[2]
    return ['set', docx, target, ...parts.slice(3).flatMap(p => ['--prop', p])]
  }
  if (verb === 'refresh') return ['refresh', docx]
  if (verb === 'raw-set') return ['raw-set', docx, ...parts.slice(1)]
  const out = [verb, docx]
  for (const a of parts.slice(1)) out.push(a.startsWith('@') ? await resolveTarget(a) : a)
  return out
}

/**
 * Render the working copy with OfficeCLI's HTML preview and screenshot the probe's page(s).
 * @param {import('@playwright/test').Browser} browser Shared browser.
 * @param {string} docx Working copy.
 * @param {string} probeId Probe id used to find its title page.
 * @param {number} pages Number of consecutive pages to capture.
 * @param {string} png Output path.
 * @returns {Promise<string>} ok or the reason the page was not found.
 */
async function snap(browser, docx, probeId, pages, png) {
  const html = join(SCRATCH, `preview-${basename(docx, '.docx')}.html`)
  const res = await officecli(['view', docx, 'html', '-o', html])
  if (res.code !== 0) return `preview failed: ${res.out.slice(0, 200)}`
  const context = await browser.newContext({ viewport: { width: 1400, height: 1200 }, deviceScaleFactor: 1 })
  try {
    const page = await context.newPage()
    await page.goto(pathToFileURL(html).href, { waitUntil: 'load', timeout: 120000 })
    await page.evaluate(() => document.fonts.ready)
    await page.waitForTimeout(800)
    // Probe titles start their own page; match "C01-01" followed by non-digit to skip body mentions.
    const box = await page.evaluate(([id, n]) => {
      const sheets = [...document.querySelectorAll('.page')]
      const start = sheets.findIndex(s => [...s.querySelectorAll('p,div,span,h1,h2,h3')].some(e => (e.textContent ?? '').replace(/\s+/g, '').startsWith(id) && e.children.length < 8))
      if (start < 0) return null
      const rects = sheets.slice(start, start + n).map(s => s.getBoundingClientRect())
      const x = Math.min(...rects.map(r => r.left)) + scrollX, y = Math.min(...rects.map(r => r.top)) + scrollY
      return { x, y, width: Math.max(...rects.map(r => r.right)) + scrollX - x, height: Math.max(...rects.map(r => r.bottom)) + scrollY - y }
    }, [probeId, pages])
    if (!box) return 'probe page not found'
    await page.screenshot({ path: png, clip: box, fullPage: true })
    return 'ok'
  } finally {
    await context.close()
  }
}

/**
 * Run every selected probe of one document on a scratch copy, then save export-ops.docx.
 * @param {import('@playwright/test').Browser} browser Shared browser.
 * @param {string} stem Document file name without extension.
 * @param {object[]} probes Probes of this document, in catalog order.
 * @returns {Promise<object[]>} Per-probe log records.
 */
async function runFile(browser, stem, probes) {
  const docx = join(SCRATCH, 'work', `${stem}.docx`)
  const dest = join(OUT, 'officecli', stem, 'edit')
  await mkdir(dest, { recursive: true })
  await mkdir(join(SCRATCH, 'work'), { recursive: true })
  await officecli(['close', docx])
  await rm(docx, { force: true })
  await copyFile(join(DOCS, `${stem}.docx`), docx)
  const log = []
  for (const probe of probes) {
    const record = { probe: probe.id, commands: [] }
    await officecli(['close', docx])
    // SNAP_ONLY_ADDED=1 replays earlier probes without re-capturing their unchanged evidence.
    const capture = !process.env.SNAP_ONLY_ADDED || ADDED.includes(probe)
    if (capture) record.before = await snap(browser, docx, probe.id, probe.pages ?? 1, join(dest, `${probe.id}-before.png`))
    const state = {}
    for (const op of probe.ops) {
      if (op[0] === 'snap') {
        await officecli(['close', docx])
        record[op[1]] = await snap(browser, docx, probe.id, probe.pages ?? 1, join(dest, `${probe.id}-${op[1]}.png`))
        continue
      }
      let args
      try {
        args = await buildArgs(docx, op, state)
      } catch (error) {
        record.commands.push({ op, code: -1, out: String(error.message) })
        continue
      }
      const res = await officecli(args)
      record.commands.push({ argv: ['officecli', ...args].join(' '), code: res.code, out: res.out.slice(0, 400) })
      const added = /^Added (\w+) at (\S+)/m.exec(res.out)
      if (added) {
        state.last = added[2]
        if (added[1] === 'paragraph') state.para = added[2]
        else if (/\/p\[@paraId=[^\]]+\]/.test(added[2])) state.para = added[2].match(/^.*\/p\[@paraId=[^\]]+\]/)[0]
        if (added[1] === 'num') state.numId = added[2].match(/@id=(\d+)/)?.[1]
      }
    }
    await officecli(['close', docx])
    if (capture) record.after = await snap(browser, docx, probe.id, probe.pages ?? 1, join(dest, `${probe.id}-after.png`))
    log.push(record)
    console.log(JSON.stringify({ probe: probe.id, failed: record.commands.filter(c => c.code !== 0).length, before: record.before, after: record.after }))
  }
  await officecli(['close', docx])
  await copyFile(docx, join(dest, 'export-ops.docx'))
  const validation = await officecli(['validate', join(dest, 'export-ops.docx')])
  log.push({ file: stem, validate: validation.out.split('\n').slice(0, 12).join('\n') })
  return log
}

const selected = PROBES.filter(p => !only.length || only.some(o => p.id.startsWith(o)))
const byFile = Map.groupBy(selected, p => p.file)
const browser = await chromium.launch({ headless: true })
const logs = []
try {
  for (const [stem, probes] of byFile) logs.push(...await runFile(browser, stem, probes))
} finally {
  await browser.close()
}
await writeFile(join(SCRATCH, `ops-log${only.length ? '-' + only.join('-') : ''}.json`), JSON.stringify(logs, null, 2) + '\n')

// The CSV always lists every probe so a partial rerun does not drop rows.
await mkdir(join(OUT, 'edit'), { recursive: true })
const csvCell = s => (/[",\n]/.test(s) ? `"${s.replaceAll('"', '""')}"` : s)
const lines = ['探针,产品,编辑,说明', ...PROBES.map(p => [p.id, 'officecli', p.verdict, p.note].map(csvCell).join(','))]
await writeFile(join(OUT, 'edit', 'officecli.csv'), '﻿' + lines.join('\n') + '\n')
console.log(`probes: ${selected.length}, csv rows: ${PROBES.length}`)
