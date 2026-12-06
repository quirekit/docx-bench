"""C07 表格：合并、重复标题行、跨页断行、嵌套、斜线表头、单元格属性、列宽、浮动、边框冲突、对齐与不规则表格。"""
from ooxml import para, run
from sections import TABLE_STYLES, tbl, tc, tr

STYLES = TABLE_STYLES
WIDTH = 9026
FLOW = ("浮动表格周围的正文应按表格的文字环绕距离绕排：表格占据的区域内不出现正文，表格以下的行恢复整行宽度。"
        "本段文字较长，用于观察环绕区域的左右边界以及表格下方文字回到全宽的位置。")


def even(n: int, total: int = WIDTH) -> list[int]:
    """Split a width into n grid columns whose sum equals the total.

    @param n Column count.
    @param total Total width in twips.
    @returns Column widths.
    """
    base = total // n
    return [base + (1 if i < total - base * n else 0) for i in range(n)]


def row(values: list[str], grid: list[int], trpr: str = "") -> str:
    """Return a row of plain cells.

    @param values Cell texts.
    @param grid Cell widths.
    @param trpr Row properties.
    @returns w:tr XML.
    """
    return tr([tc(v, w) for v, w in zip(values, grid)], trpr)


def lines(prefix: str, count: int) -> list[str]:
    """Return numbered one-line paragraphs for a tall cell.

    @param prefix Text before the line number.
    @param count Number of lines.
    @returns Paragraph XML list.
    """
    return [para(f"{prefix}第 {i:02d} 行") for i in range(1, count + 1)]


def note(text: str) -> str:
    """Return a grey explanatory paragraph.

    @param text Explanation.
    @returns Paragraph XML.
    """
    return para(run(text, '<w:color w:val="7F7F7F"/><w:sz w:val="18"/>'), '<w:spacing w:before="120" w:after="60"/>')


def border(side: str, val: str, sz: int, color: str) -> str:
    """Return one border element.

    @param side top, left, bottom, right, insideH, insideV, tl2br or tr2bl.
    @param val Border style.
    @param sz Width in eighths of a point.
    @param color Hex colour or auto.
    @returns Border XML.
    """
    return f'<w:{side} w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'


def shd(fill: str, val: str = "clear", color: str = "auto") -> str:
    """Return cell shading.

    @param fill Background colour.
    @param val Pattern.
    @param color Pattern colour.
    @returns w:shd XML.
    """
    return f'<w:shd w:val="{val}" w:color="{color}" w:fill="{fill}"/>'


def centered(text: str) -> str:
    """Return a centred paragraph.

    @param text Text.
    @returns Paragraph XML.
    """
    return para(text, '<w:jc w:val="center"/>')


G5 = even(5)
MERGE = tbl([
    tr([tc(centered("第一行五列横向合并"), WIDTH, '<w:gridSpan w:val="5"/>')]),
    tr([tc("纵向合并 3 行", G5[0], '<w:vMerge w:val="restart"/><w:vAlign w:val="center"/>'),
        tc(centered("横向合并 2 列"), G5[1] + G5[2], '<w:gridSpan w:val="2"/>'), tc("D2", G5[3]), tc("E2", G5[4])]),
    tr([tc("", G5[0], "<w:vMerge/>"), tc("B3", G5[1]), tc("C3", G5[2]),
        tc(centered("2 × 2 合并"), G5[3] + G5[4], '<w:gridSpan w:val="2"/><w:vMerge w:val="restart"/><w:vAlign w:val="center"/>')]),
    tr([tc("", G5[0], "<w:vMerge/>"), tc("B4", G5[1]), tc("C4", G5[2]),
        tc("", G5[3] + G5[4], '<w:gridSpan w:val="2"/><w:vMerge/>')]),
    row(["A5", "B5", "C5", "D5", "E5"], G5),
], G5)

G_REPEAT = [1200, 4826, 3000]
REPEAT = tbl([row(["序号", "项目名称", "状态"], G_REPEAT, "<w:tblHeader/>"),
              row(["No.", "Item", "Status"], G_REPEAT, "<w:tblHeader/>")]
             + [row([str(i), f"项目 {i:02d}", "已完成" if i % 3 else "进行中"], G_REPEAT) for i in range(1, 73)], G_REPEAT)

G_SPLIT = [2000, 7026]
SPLIT = tbl([
    tr([tc("第 1 行：允许跨页断开（30 行）", G_SPLIT[0]), tc(lines("第 1 行 ", 30), G_SPLIT[1])]),
    tr([tc("第 2 行：禁止跨页断开（30 行），整行移到下一页", G_SPLIT[0]), tc(lines("第 2 行 ", 30), G_SPLIT[1])], "<w:cantSplit/>"),
    tr([tc("第 3 行：允许跨页断开（30 行），从第 2 页下部开始并延续到第 3 页", G_SPLIT[0]), tc(lines("第 3 行 ", 30), G_SPLIT[1])]),
], G_SPLIT)

G_INNER = [1400, 1400, 1400]
INNER = tbl([row(["内 1", "内 2", "内 3"], G_INNER), row(["内 4", "内 5", "内 6"], G_INNER),
             row(["内 7", "内 8", "内 9"], G_INNER)], G_INNER, '<w:jc w:val="center"/>')
G2 = even(2)
NESTED = tbl([
    tr([tc(["外层单元格 A1，下面嵌入一个 3 × 3 表格：", INNER, para("嵌套表格之后的段落。")], G2[0]), tc("外层单元格 B1", G2[1])]),
    tr([tc("外层单元格 A2", G2[0]), tc(["外层单元格 B2 也嵌套一个表格：",
                                         tbl([row(["甲", "乙"], [1500, 1500]), row(["丙", "丁"], [1500, 1500])], [1500, 1500])], G2[1])]),
], G2)

G_DIAG = [1826, 1800, 1800, 1800, 1800]
DIAGONAL = tbl([
    tr([tc([para("季度", '<w:jc w:val="right"/>'), para("部门", '<w:jc w:val="left"/>')], G_DIAG[0],
           f'<w:tcBorders>{border("tl2br", "single", 4, "auto")}</w:tcBorders>')]
       + [tc(centered(q), w) for q, w in zip(["一季度", "二季度", "三季度", "四季度"], G_DIAG[1:])], '<w:trHeight w:val="680"/>'),
    row(["研发部", "12", "15", "18", "20"], G_DIAG),
    row(["市场部", "8", "9", "11", "14"], G_DIAG),
    tr([tc("反斜线单元格", G_DIAG[0], f'<w:tcBorders>{border("tr2bl", "single", 4, "auto")}</w:tcBorders>')]
       + [tc(v, w) for v, w in zip(["5", "6", "7", "8"], G_DIAG[1:])], '<w:trHeight w:val="680"/>'),
], G_DIAG)

G3 = even(3)
MARGINS = tbl([
    row(["表格级单元格边距：上下 0.2 cm、左右 0.5 cm", "同左", "同左"], G3),
    tr([tc("本单元格单独设置左边距 1 cm", G3[0], '<w:tcMar><w:left w:w="567" w:type="dxa"/></w:tcMar>'),
        tc("默认", G3[1]), tc("默认", G3[2])]),
], G3, '<w:tblCellMar><w:top w:w="113" w:type="dxa"/><w:left w:w="284" w:type="dxa"/>'
       '<w:bottom w:w="113" w:type="dxa"/><w:right w:w="284" w:type="dxa"/></w:tblCellMar>')
G6 = even(6)
ALIGN = tbl([tr([tc(t, w, p) for t, w, p in zip(
    ["顶端对齐", "垂直居中", "底端对齐", "竖排文字", "旋转 90 度", "旋转 270 度"], G6,
    ['<w:vAlign w:val="top"/>', '<w:vAlign w:val="center"/>', '<w:vAlign w:val="bottom"/>',
     '<w:textDirection w:val="tbRlV"/>', '<w:textDirection w:val="tbRl"/>', '<w:textDirection w:val="btLr"/>'])],
    '<w:trHeight w:val="1700"/>')], G6)

G_FIX = [1200, 3000, 4826]
FIXED = tbl([row(["固定列宽", "列宽固定为 5.29 cm", "第一列中的长英文单词会在列内强制折断"], G_FIX),
             row(["Supercalifragilisticexpialidocious", "列宽不随内容改变", "Content does not widen columns"], G_FIX)],
            G_FIX, '<w:tblLayout w:type="fixed"/>', width=f'<w:tblW w:w="{WIDTH}" w:type="dxa"/>')
G_AUTO = [1100, 2200, 1500]
AUTO = tbl([row(["编号", "根据内容调整", "短"], G_AUTO), row(["1", "列宽由最长内容决定", "较长的一格"], G_AUTO)], G_AUTO)
G_PCT = even(3)
WINDOW = tbl([tr([tc(t, 1667, width_type="pct") for t in ["根据窗口调整", "表格宽度 100%", "各列按比例"]]),
              tr([tc(t, 1667, width_type="pct") for t in ["A", "B", "C"]])],
             G_PCT, width='<w:tblW w:w="5000" w:type="pct"/>')

G_FLOAT = [1400, 1800]
FLOAT_POS = '<w:tblpPr w:leftFromText="180" w:rightFromText="180" w:vertAnchor="text" w:horzAnchor="margin" w:tblpXSpec="{x}" w:tblpY="{y}"/><w:tblOverlap w:val="never"/>'
FLOAT_RIGHT = tbl([row(["浮动表格", "右侧环绕"], G_FLOAT), row(["文字", "距正文 0.32 cm"], G_FLOAT),
                   row(["位置", "相对页边距靠右"], G_FLOAT)], G_FLOAT, floating=FLOAT_POS.format(x="right", y=120))
FLOAT_LEFT = tbl([row(["浮动表格", "左侧"], G_FLOAT), row(["环绕", "正文在右"], G_FLOAT)],
                 G_FLOAT, floating=FLOAT_POS.format(x="left", y=60))

G4 = even(4)
CONFLICT = tbl([
    row(["表格外框 1.5 磅", "内框 0.5 磅", "", ""], G4),
    tr([tc("下边框：红色双线", G4[0], f'<w:tcBorders>{border("bottom", "double", 6, "C00000")}</w:tcBorders>'),
        tc("右边框：绿色 3 磅", G4[1], f'<w:tcBorders>{border("right", "single", 24, "00B050")}</w:tcBorders>'),
        tc("左边框：蓝色虚线 0.5 磅", G4[2], f'<w:tcBorders>{border("left", "dashed", 4, "2E74B5")}</w:tcBorders>'),
        tc("四边无边框", G4[3], '<w:tcBorders><w:top w:val="nil"/><w:left w:val="nil"/><w:bottom w:val="nil"/>'
                                 '<w:right w:val="nil"/></w:tcBorders>')]),
    tr([tc("上边框：蓝色 2.25 磅", G4[0], f'<w:tcBorders>{border("top", "single", 18, "2E74B5")}</w:tcBorders>'),
        tc("纯色底纹", G4[1], shd("FFE699")), tc("图案底纹 25%", G4[2], shd("FFFFFF", "pct25", "2E74B5")),
        tc("横条纹底纹", G4[3], shd("DEEAF6", "horzStripe", "9DC3E6"))]),
], G4, f'<w:tblBorders>{border("top", "single", 12, "auto")}{border("left", "single", 12, "auto")}'
       f'{border("bottom", "single", 12, "auto")}{border("right", "single", 12, "auto")}'
       f'{border("insideH", "single", 4, "auto")}{border("insideV", "single", 4, "auto")}</w:tblBorders>', style="")

G_SMALL = [2000, 2000]


def small(label: str, tblpr: str) -> str:
    """Return a 2 × 2 table for the alignment probe.

    @param label Text of the first cell.
    @param tblpr Alignment and indent properties.
    @returns w:tbl XML.
    """
    return tbl([row([label, "B1"], G_SMALL), row(["A2", "B2"], G_SMALL)], G_SMALL, tblpr,
               width='<w:tblW w:w="4000" w:type="dxa"/>')


G_IRR = [1504, 1504, 1505, 1504, 1505, 1504]
IRREGULAR = tbl([
    row([f"1-{i}" for i in range(1, 7)], G_IRR),
    tr([tc(f"2-{i}", G_IRR[i]) for i in range(1, 5)],
       '<w:gridBefore w:val="1"/><w:gridAfter w:val="1"/><w:wBefore w:w="1504" w:type="dxa"/><w:wAfter w:w="1504" w:type="dxa"/>'),
    tr([tc(f"3-{i}（跨 2 列）", G_IRR[2 * i - 2] + G_IRR[2 * i - 1], '<w:gridSpan w:val="2"/>') for i in range(1, 4)]),
    tr([tc("4-1（跨 2 列）", G_IRR[2] + G_IRR[3], '<w:gridSpan w:val="2"/>'), tc("4-2（跨 2 列）", G_IRR[4] + G_IRR[5], '<w:gridSpan w:val="2"/>')],
       '<w:gridBefore w:val="2"/><w:wBefore w:w="3008" w:type="dxa"/>'),
    tr([tc("5-1", G_IRR[0]), tc("5-2（跨 3 列）", sum(G_IRR[1:4]), '<w:gridSpan w:val="3"/>')],
       '<w:gridAfter w:val="2"/><w:wAfter w:w="3009" w:type="dxa"/>'),
], G_IRR)

PROBES = {
    "C07-01": MERGE + "<w:p/>",
    "C07-02": note("本探针跨 2 页。前两行勾选“在各页顶端以标题行形式重复出现”，第 2 页顶部应重复这两行。") + REPEAT + "<w:p/>",
    "C07-03": note("本探针跨 3 页。第 1 行允许跨页，第 2 行禁止跨页断开，第 3 行允许跨页。") + SPLIT + "<w:p/>",
    "C07-04": NESTED + "<w:p/>",
    "C07-05": note("左上角单元格有左上到右下的斜线，“季度”右上、“部门”左下；最后一行首格有右上到左下的斜线。") + DIAGONAL + "<w:p/>",
    "C07-06": MARGINS + note("第二个表格行高至少 3 cm，依次为顶端、居中、底端对齐与三种文字方向。") + ALIGN + "<w:p/>",
    "C07-07": note("固定列宽：表格宽 15.92 cm，列宽 2.12 / 5.29 / 8.51 cm，长单词在列内折断。") + FIXED
    + note("根据内容调整：表格宽度自动，列宽随内容伸缩。") + AUTO
    + note("根据窗口调整：表格宽度为版心的 100%，三列各占三分之一。") + WINDOW + "<w:p/>",
    "C07-08": note("第一个表格浮动于页边距右侧，下方段落从左侧绕排；第二个表格浮动于左侧，正文在其右侧绕排。")
    + FLOAT_RIGHT + para(FLOW * 3) + FLOAT_LEFT + para(FLOW * 3),
    "C07-09": note("单元格边框优先于表格边框；相邻单元格的边框冲突时，Word 按线宽与线型的优先规则保留其中一条。")
    + CONFLICT + "<w:p/>",
    "C07-10": note("左对齐并左缩进 1.48 cm：") + small("左缩进", '<w:tblInd w:w="840" w:type="dxa"/>')
    + note("居中：") + small("居中", '<w:jc w:val="center"/>')
    + note("右对齐：") + small("右对齐", '<w:jc w:val="right"/>')
    + note("左对齐、负缩进 −0.5 cm，伸入左页边距：") + small("负缩进", '<w:tblInd w:w="-284" w:type="dxa"/>') + "<w:p/>",
    "C07-11": note("网格 6 列：第 2 行前空 1 列、后空 1 列；第 3 行三格各跨 2 列；第 4 行前空 2 列；第 5 行后空 2 列。")
    + IRREGULAR + "<w:p/>",
}
