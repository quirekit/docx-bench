"""C03 样式：继承链、文档默认格式、字符与链接样式、表格样式条件格式、直接格式覆盖。"""
from ooxml import para, run
from sections import TABLE_STYLES, tbl, tc, tr

HEADING_RPR = '<w:b/><w:bCs/><w:kern w:val="44"/><w:sz w:val="44"/><w:szCs w:val="44"/>'
H2_RPR = '<w:rFonts w:ascii="Arial" w:eastAsia="黑体" w:hAnsi="Arial"/><w:b/><w:bCs/><w:sz w:val="32"/><w:szCs w:val="32"/>'


def _style(kind: str, sid: str, name: str, body: str, based: str | None = None, extra: str = "") -> str:
    """Return a style definition.

    @param kind paragraph, character or table.
    @param sid Style id.
    @param name Style name.
    @param body w:pPr, w:rPr, w:tblPr and w:tblStylePr XML in schema order.
    @param based Parent style id.
    @param extra Elements between w:basedOn and w:pPr (next, link, uiPriority, qFormat).
    @returns w:style XML.
    """
    parent = f'<w:basedOn w:val="{based}"/>' if based else ""
    custom = "" if sid in ("Heading1", "Heading2") else ' w:customStyle="1"'
    return f'<w:style w:type="{kind}"{custom} w:styleId="{sid}"><w:name w:val="{name}"/>{parent}{extra}{body}</w:style>'


def _cond(kind: str, body: str) -> str:
    """Return a conditional table style part.

    @param kind Condition type.
    @param body w:rPr, w:tblPr and w:tcPr XML in schema order.
    @returns w:tblStylePr XML.
    """
    return f'<w:tblStylePr w:type="{kind}">{body}</w:tblStylePr>'


def _fill(color: str) -> str:
    """Return a cell shading.

    @param color Fill colour.
    @returns w:tcPr containing w:shd.
    """
    return f'<w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="{color}"/></w:tcPr>'


STYLES = TABLE_STYLES + "".join([
    _style("paragraph", "Heading1", "heading 1",
           '<w:pPr><w:keepNext/><w:keepLines/><w:spacing w:before="340" w:after="330" w:line="578" w:lineRule="auto"/>'
           f'<w:outlineLvl w:val="0"/></w:pPr><w:rPr>{HEADING_RPR}</w:rPr>', "Normal",
           '<w:next w:val="Normal"/><w:link w:val="Heading1Char"/><w:uiPriority w:val="9"/><w:qFormat/>'),
    _style("character", "Heading1Char", "标题 1 字符", f"<w:rPr>{HEADING_RPR}</w:rPr>", "DefaultParagraphFont",
           '<w:link w:val="Heading1"/><w:uiPriority w:val="9"/>'),
    _style("paragraph", "Heading2", "heading 2",
           '<w:pPr><w:keepNext/><w:keepLines/><w:spacing w:before="260" w:after="260" w:line="416" w:lineRule="auto"/>'
           f'<w:outlineLvl w:val="1"/></w:pPr><w:rPr>{H2_RPR}</w:rPr>', "Normal",
           '<w:next w:val="Normal"/><w:link w:val="Heading2Char"/><w:uiPriority w:val="9"/><w:unhideWhenUsed/><w:qFormat/>'),
    _style("character", "Heading2Char", "标题 2 字符", f"<w:rPr>{H2_RPR}</w:rPr>", "DefaultParagraphFont",
           '<w:link w:val="Heading2"/><w:uiPriority w:val="9"/>'),
    _style("paragraph", "ProbeHeadingDerived", "派生标题",
           '<w:rPr><w:color w:val="2E74B5"/><w:sz w:val="36"/><w:szCs w:val="36"/></w:rPr>', "Heading1",
           '<w:next w:val="Normal"/><w:qFormat/>'),
    _style("paragraph", "ProbeLevel1", "继承层级 1",
           '<w:pPr><w:ind w:firstLineChars="200" w:firstLine="420"/></w:pPr>'
           '<w:rPr><w:rFonts w:eastAsia="楷体"/><w:color w:val="1F4E79"/></w:rPr>', "Normal", "<w:qFormat/>"),
    _style("paragraph", "ProbeLevel2", "继承层级 2",
           '<w:pPr><w:spacing w:line="360" w:lineRule="auto"/></w:pPr><w:rPr><w:b/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>',
           "ProbeLevel1", "<w:qFormat/>"),
    _style("paragraph", "ProbeLevel3", "继承层级 3",
           '<w:pPr><w:ind w:leftChars="400" w:left="840" w:firstLineChars="0" w:firstLine="0"/></w:pPr>'
           '<w:rPr><w:b w:val="0"/><w:i/><w:color w:val="C00000"/></w:rPr>', "ProbeLevel2", "<w:qFormat/>"),
    _style("paragraph", "ProbePlain", "无基准样式", '<w:pPr><w:spacing w:after="120"/></w:pPr>', None, "<w:qFormat/>"),
    _style("character", "ProbeEmphasis", "强调字符", '<w:rPr><w:b/><w:color w:val="C00000"/></w:rPr>',
           "DefaultParagraphFont", "<w:qFormat/>"),
    _style("character", "ProbeEmphasisUnderline", "强调字符加下划线", '<w:rPr><w:u w:val="single"/></w:rPr>',
           "ProbeEmphasis", "<w:qFormat/>"),
    _style("table", "ProbeTable", "探针表格样式",
           '<w:pPr><w:jc w:val="center"/></w:pPr>'
           '<w:tblPr><w:tblStyleRowBandSize w:val="1"/><w:tblStyleColBandSize w:val="1"/><w:tblBorders>'
           '<w:top w:val="single" w:sz="8" w:space="0" w:color="4472C4"/><w:bottom w:val="single" w:sz="8" w:space="0" w:color="4472C4"/>'
           '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="8EAADB"/></w:tblBorders></w:tblPr>'
           + _cond("firstRow", '<w:rPr><w:b/><w:color w:val="FFFFFF"/></w:rPr>' + _fill("4472C4"))
           + _cond("lastRow", '<w:rPr><w:b/></w:rPr><w:tcPr><w:tcBorders><w:top w:val="double" w:sz="4" w:space="0" w:color="4472C4"/>'
                   '</w:tcBorders></w:tcPr>')
           + _cond("firstCol", '<w:rPr><w:b/><w:color w:val="2F5496"/></w:rPr>')
           + _cond("lastCol", '<w:rPr><w:i/></w:rPr>')
           + _cond("band1Vert", _fill("D9E2F3"))
           + _cond("band1Horz", _fill("D9E2F3")),
           "TableNormal", '<w:uiPriority w:val="49"/>'),
])

GRID4 = [2256, 2256, 2257, 2257]
GRID5 = [1805, 1805, 1805, 1805, 1806]


def _row(values: list[str], grid: list[int]) -> str:
    """Return a plain table row.

    @param values Cell texts.
    @param grid Column widths.
    @returns w:tr XML.
    """
    return tr([tc(v, w) for v, w in zip(values, grid)])


def _look(first_row: int, last_row: int, first_col: int, last_col: int, no_h: int, no_v: int) -> str:
    """Return w:tblLook with the hexadecimal value matching its flags.

    @param first_row Header row formatting.
    @param last_row Total row formatting.
    @param first_col First column formatting.
    @param last_col Last column formatting.
    @param no_h Disable banded rows.
    @param no_v Disable banded columns.
    @returns w:tblLook XML.
    """
    val = first_row * 0x20 + last_row * 0x40 + first_col * 0x80 + last_col * 0x100 + no_h * 0x200 + no_v * 0x400
    return (f'<w:tblLook w:val="{val:04X}" w:firstRow="{first_row}" w:lastRow="{last_row}" w:firstColumn="{first_col}" '
            f'w:lastColumn="{last_col}" w:noHBand="{no_h}" w:noVBand="{no_v}"/>')


TABLE_A = tbl([_row(["地区", "一季度", "二季度", "三季度"], GRID4), _row(["华东", "120", "135", "150"], GRID4),
               _row(["华南", "98", "104", "117"], GRID4), _row(["西部", "76", "81", "90"], GRID4),
               _row(["合计", "294", "320", "357"], GRID4)],
              GRID4, style="ProbeTable", look=_look(1, 1, 1, 0, 0, 1))
TABLE_B = tbl([_row(["指标", "甲", "乙", "丙", "丁"], GRID5), _row(["速度", "3", "5", "4", "2"], GRID5),
               _row(["精度", "4", "3", "5", "4"], GRID5), _row(["成本", "2", "4", "3", "5"], GRID5)],
              GRID5, style="ProbeTable", look=_look(1, 0, 1, 1, 1, 0))


def _note(text: str) -> str:
    """Return an explanatory paragraph in Normal style.

    @param text Explanation.
    @returns Paragraph XML.
    """
    return para(run(text, '<w:color w:val="7F7F7F"/><w:sz w:val="18"/>'), '<w:spacing w:before="120"/>')


PROBES = {
    "C03-01": para("一级标题（标题 1）", style="Heading1")
    + para("派生标题：基于“标题 1”，改为蓝色小二号；修改“标题 1”的字体后本行随之变化", style="ProbeHeadingDerived")
    + para("继承层级 1：基于“正文”，首行缩进 2 字符、中文楷体、深蓝色。" + "其余格式来自正文样式与文档默认格式。" * 2, style="ProbeLevel1")
    + para("继承层级 2：基于层级 1，追加 1.5 倍行距、加粗、小四号；首行缩进、楷体与深蓝色均继承自层级 1。" * 2, style="ProbeLevel2")
    + para("继承层级 3：基于层级 2，覆盖为不加粗、倾斜、红色，取消首行缩进并左缩进 4 字符；1.5 倍行距与小四号继承自层级 2。" * 2,
           style="ProbeLevel3")
    + para("二级标题（标题 2）", style="Heading2"),
    "C03-02": _note("下一段没有段落样式和任何直接格式，应使用正文样式：宋体 / Times New Roman 五号、两端对齐。")
    + para("无样式段落：永和九年，岁在癸丑。The quick brown fox jumps over the lazy dog 0123456789。" * 2)
    + _note("下一段使用不基于任何样式的段落样式，只设段后 6 磅，字体字号直接来自文档默认格式，不继承正文样式的孤行控制设置。")
    + para("无基准样式段落：Document defaults apply directly to this paragraph。" * 2, style="ProbePlain")
    + _note("下一段显式引用正文样式，应与第一段完全一致。")
    + para("显式正文段落：永和九年，岁在癸丑。The quick brown fox jumps over the lazy dog 0123456789。" * 2, style="Normal"),
    "C03-03": para(run("普通文字，") + run("强调字符样式（加粗红色）", '<w:rStyle w:val="ProbeEmphasis"/>') + run("，")
                   + run("基于强调字符再加下划线", '<w:rStyle w:val="ProbeEmphasisUnderline"/>') + run("。"))
    + para("标题 2 段落使用链接样式", style="Heading2")
    + para(run("正文中的部分文字应用链接样式“标题 2”：") + run("此处只取字符格式", '<w:rStyle w:val="Heading2Char"/>')
           + run("，段落本身保持正文格式。"))
    + para(run("正文中应用“标题 1 字符”：") + run("大号加粗", '<w:rStyle w:val="Heading1Char"/>') + run("，行距随字号增大。")),
    "C03-04": _note("表 1：启用标题行、汇总行、首列与镶边行（每隔一行着色）。") + TABLE_A
    + _note("表 2：启用标题行、首列、末列与镶边列（每隔一列着色），关闭镶边行。") + TABLE_B + "<w:p/>",
    "C03-05": para(run("标题 1 + 直接格式：红色、小三号", '<w:color w:val="FF0000"/><w:sz w:val="30"/><w:szCs w:val="30"/>'),
                   style="Heading1")
    + para("继承层级 1 + 直接段落格式：居中、取消首行缩进；字体颜色仍来自样式。",
           '<w:ind w:firstLineChars="0" w:firstLine="0"/><w:jc w:val="center"/>', "ProbeLevel1")
    + para(run("强调字符样式 + 直接格式：", "")
           + run("取消加粗并改为绿色", '<w:rStyle w:val="ProbeEmphasis"/><w:b w:val="0"/><w:color w:val="00B050"/>')
           + run("；") + run("保留样式格式", '<w:rStyle w:val="ProbeEmphasis"/>') + run("。"))
    + para(run("段落样式加粗 + 直接加粗：") + run("仍为加粗", "<w:b/>") + run("。"), style="ProbeLevel2")
    + para(run("段落样式加粗 + 字符样式加粗（加粗是切换属性，结果以 Word 为准）：")
           + run("切换属性示例", '<w:rStyle w:val="ProbeEmphasis"/>') + run("。"), style="ProbeLevel2"),
}
