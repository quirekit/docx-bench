"""C02 段落：对齐、缩进、行距、间距、制表位、边框底纹、分页控制、首字下沉、中文版式与大纲级别。"""
from ooxml import para, run

TEXT = "段落是版面排列的基本单位，对齐、缩进与行距共同决定一段文字在页面上的形状。本段用于观察换行位置、行首对齐与行间距离。Paragraph layout sample."
LONG = ("排版引擎先按可用宽度把文字断成若干行，再根据对齐方式分配每行的剩余空间，最后按行距与段落间距把各行依次叠放到页面上。"
        "同一段文字在不同宽度、不同字体下会得到不同的断行结果，因此判定时应关注行首行尾的字符与每行的起止位置。")
TAB = "<w:r><w:tab/></w:r>"
EXACT = '<w:spacing w:line="312" w:lineRule="exact"/>'
NARROW = '<w:ind w:right="196"/>'


def _label(text: str) -> str:
    """Return a small grey caption paragraph naming the next sample.

    @param text Caption text.
    @returns Paragraph XML.
    """
    return para(run(text, '<w:color w:val="7F7F7F"/><w:sz w:val="18"/>'), '<w:spacing w:before="120"/><w:jc w:val="left"/>')


def _hanzi(n: int) -> str:
    """Return n Chinese characters without punctuation.

    @param n Character count.
    @returns Text.
    """
    base = "行首行尾禁则用于避免标点出现在不该出现的位置这一规则由排版引擎在断行时执行"
    return (base * (n // len(base) + 1))[:n]


def _filler(count: int, start: int) -> str:
    """Return one-line filler paragraphs with exact 15.6 pt line height.

    @param count Number of paragraphs.
    @param start Number of the first filler line.
    @returns Paragraph XML.
    """
    return "".join(para(f"填充行 {i:02d}", EXACT) for i in range(start, start + count))


def _lines(texts: list[str], ppr: str) -> str:
    """Return one paragraph whose lines are separated by text-wrapping breaks.

    @param texts Text of each line.
    @param ppr Paragraph properties.
    @returns Paragraph XML.
    """
    return para("<w:r><w:br/></w:r>".join(run(t) for t in texts), ppr)


def _toc_line(title: str, page: str, leader: str) -> str:
    """Return a contents-like line ending at a right tab with a leader.

    @param title Entry text.
    @param page Page number text.
    @param leader Tab leader value.
    @returns Paragraph XML.
    """
    return para(run(title) + TAB + run(page), f'<w:tabs><w:tab w:val="right" w:leader="{leader}" w:pos="9020"/></w:tabs>')


BOX = ('<w:pBdr><w:top w:val="single" w:sz="4" w:space="1" w:color="auto"/><w:left w:val="single" w:sz="4" w:space="4" w:color="auto"/>'
       '<w:bottom w:val="single" w:sz="4" w:space="1" w:color="auto"/><w:right w:val="single" w:sz="4" w:space="4" w:color="auto"/>{between}</w:pBdr>'
       '<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>')


def _box(fill: str = "F2F2F2", between: bool = False, color: str = "auto") -> str:
    """Return paragraph border and shading properties.

    @param fill Shading fill colour.
    @param between Whether a border is drawn between paragraphs of the same box.
    @param color Border colour.
    @returns w:pBdr and w:shd XML.
    """
    sep = f'<w:between w:val="single" w:sz="4" w:space="1" w:color="{color}"/>' if between else ""
    return BOX.replace("{between}", sep).replace('w:color="auto"/>', f'w:color="{color}"/>').replace("{fill}", fill)


DROP = ('<w:keepNext/><w:framePr w:dropCap="{kind}" w:lines="3" w:wrap="around" w:vAnchor="text" w:hAnchor="{anchor}"/>'
        '<w:spacing w:line="936" w:lineRule="exact"/><w:textAlignment w:val="baseline"/>'
        '<w:rPr><w:position w:val="-6"/><w:sz w:val="88"/><w:szCs w:val="88"/></w:rPr>')
DROP_RPR = '<w:position w:val="-6"/><w:sz w:val="88"/><w:szCs w:val="88"/>'

PROBES = {
    "C02-01": "".join(_label(lbl) + para(TEXT, f'<w:jc w:val="{val}"/>') for lbl, val in [
        ("左对齐 left", "left"), ("居中 center", "center"), ("右对齐 right", "right"),
        ("两端对齐 both", "both"), ("分散对齐 distribute", "distribute")])
    + _label("分散对齐的单行短段落") + para("分散对齐短句", '<w:jc w:val="distribute"/>'),
    "C02-02": _label("左缩进 2 字符、右缩进 2 字符") + para(LONG, '<w:ind w:leftChars="200" w:left="420" w:rightChars="200" w:right="420"/>')
    + _label("首行缩进 2 字符") + para(LONG, '<w:ind w:firstLineChars="200" w:firstLine="420"/>')
    + _label("悬挂缩进 2 字符") + para(LONG, '<w:ind w:left="420" w:hangingChars="200" w:hanging="420"/>')
    + _label("左缩进 4 字符 + 首行缩进 2 字符（以磅为单位：左 42 磅、首行 21 磅）") + para(LONG, '<w:ind w:left="840" w:firstLine="420"/>'),
    "C02-03": "".join(_label(lbl) + para(TEXT, f'<w:spacing w:line="{line}" w:lineRule="{rule}"/>') for lbl, line, rule in [
        ("单倍行距", 240, "auto"), ("1.5 倍行距", 360, "auto"), ("多倍行距 2.5", 600, "auto"),
        ("最小值 20 磅", 400, "atLeast"), ("固定值 28 磅", 560, "exact")]),
    "C02-04": para("段后 12 磅的段落。", '<w:spacing w:after="240"/>')
    + para("段前 6 磅、段后 0 的段落。", '<w:spacing w:before="120" w:after="0"/>')
    + para("段前 1 行、段后 0.5 行（以行为单位）。", '<w:spacing w:before="312" w:beforeLines="100" w:after="156" w:afterLines="50"/>')
    + para("下一段：段前 1 行。", '<w:spacing w:before="312" w:beforeLines="100"/>')
    + para("上段段后 24 磅。", '<w:spacing w:after="480"/>')
    + para("本段段前 12 磅：两段之间的距离按 Word 对段后与下段段前的处理方式确定。", '<w:spacing w:before="240"/>')
    + _label("以下三段同为“正文”样式并勾选“不在相同样式的段落间增加间距”，各设段前段后 12 磅")
    + "".join(para(f"相同样式段落 {i}", '<w:spacing w:before="240" w:after="240"/><w:contextualSpacing/>') for i in (1, 2, 3))
    + para("普通段落（段前 0）。"),
    "C02-05": para(TAB + run("左对齐") + TAB + run("居中对齐") + TAB + run("右对齐"),
                   '<w:tabs><w:tab w:val="left" w:pos="840"/><w:tab w:val="center" w:pos="4513"/><w:tab w:val="right" w:pos="9020"/></w:tabs>')
    + para(TAB + run("Left") + TAB + run("Center text") + TAB + run("Right text"),
           '<w:tabs><w:tab w:val="left" w:pos="840"/><w:tab w:val="center" w:pos="4513"/><w:tab w:val="right" w:pos="9020"/></w:tabs>')
    + _label("小数点对齐制表位（4513）")
    + "".join(para(run(lbl) + TAB + run(num), '<w:tabs><w:tab w:val="decimal" w:pos="4513"/></w:tabs>') for lbl, num in [
        ("金额", "12.5"), ("数量", "1234.567"), ("比例", "0.25"), ("差额", "-88.0"), ("整数", "42")])
    + _label("右对齐制表位与前导符：点、短横线、下划线、中点")
    + _toc_line("第一章　总则", "1", "dot") + _toc_line("第二章　版面", "12", "hyphen")
    + _toc_line("第三章　段落", "23", "underscore") + _toc_line("第四章　表格", "34", "middleDot"),
    "C02-06": _label("三段边框与底纹完全相同，应合并为一个框")
    + "".join(para(f"同一框内的第 {i} 段。{TEXT[:30]}", _box()) for i in (1, 2, 3))
    + _label("相同边框并设置段间线，合并为一个框，段落之间有横线")
    + "".join(para(f"带段间线的第 {i} 段。", _box("DEEAF6", between=True)) for i in (1, 2, 3))
    + _label("边框颜色不同的相邻段落，各自成框")
    + para("红色边框段落。", _box("FFFFFF", color="C00000")) + para("蓝色边框段落。", _box("FFFFFF", color="2E74B5"))
    + _label("边框相同但缩进不同的相邻段落，各自成框")
    + para("无缩进的框。", _box()) + para("左缩进 4 字符的框。", _box() + '<w:ind w:left="840"/>'),
    "C02-07": para("本探针跨 5 页。第 2 页：段前分页与孤行控制；第 3 页：与下段同页；第 4–5 页：段中不分页。"
                   "以下各段均为固定行距 15.6 磅，每页恰好排 44 行。")
    + para("【段前分页】本段设置段前分页，从新页第 1 行开始。", "<w:pageBreakBefore/>" + EXACT)
    + _filler(42, 2)
    + _lines(["【孤行控制】本段共 3 行并开启孤行控制，", "若不控制，第 1 行会单独留在上一页末行；", "开启后整段移到下一页。"],
             "<w:widowControl/>" + EXACT)
    + _filler(40, 4)
    + para(run("【与下段同页】本标题应与下一段同在第 4 页", "<w:b/>"), "<w:keepNext/>" + EXACT)
    + para("紧随标题的正文段落。", EXACT)
    + _filler(40, 3)
    + _lines(["【段中不分页】本段共 4 行，未开孤行控制，", "若不设置段中不分页，会在第 2 行后拆到下一页；",
              "设置后整段移到第 5 页。", "本段最后一行。"], "<w:keepLines/>" + EXACT),
    "C02-08": _label("首字下沉 3 行")
    + para(run("春", DROP_RPR), DROP.replace("{kind}", "drop").replace("{anchor}", "text"))
    + para(LONG + LONG[:40])
    + _label("首字悬挂 3 行（位于左页边距中）")
    + para(run("夏", DROP_RPR), DROP.replace("{kind}", "margin").replace("{anchor}", "page"))
    + para(LONG + LONG[:40]),
    "C02-09": _label("标点挤压（文档设置“只压缩标点符号”）：连续标点应压缩为半宽")
    + para("他说：“这是《排版手册》（第二版）。”——“好的！”「引号」、【方括号】，……结束。")
    + _label("以下各段右缩进 196 缇，每行恰好排 42 个汉字。第 43 个字符为句号，默认允许标点溢出边界，句号挂在行尾")
    + para(_hanzi(42) + "。这一句号不应出现在第二行行首。", NARROW)
    + _label("同一文字关闭“允许标点溢出边界”，Word 将前一个汉字带到下一行以避免句号位于行首")
    + para(_hanzi(42) + "。这一句号不应出现在第二行行首。", '<w:overflowPunct w:val="0"/>' + NARROW)
    + _label("同一文字关闭“按中文习惯控制首尾字符”，句号可以位于行首")
    + para(_hanzi(42) + "。这一句号不应出现在第二行行首。", '<w:kinsoku w:val="0"/><w:overflowPunct w:val="0"/>' + NARROW)
    + _label("第 42 个字符为左括号，行尾禁则把它移到下一行")
    + para(_hanzi(41) + "（括号内容）随后的文字。", NARROW)
    + _label("中西文之间、中文与数字之间自动加空（默认开启）")
    + para("使用Word 2016编辑DOCX文件共3次，耗时12分钟。")
    + _label("同一文字关闭自动调整中西文与中文数字间距")
    + para("使用Word 2016编辑DOCX文件共3次，耗时12分钟。", '<w:autoSpaceDE w:val="0"/><w:autoSpaceDN w:val="0"/>'),
    "C02-10": para("以下段落均为“正文”样式，仅通过段落属性设置大纲级别，应出现在导航窗格并带有层级。")
    + para(run("大纲 1 级：总体说明", "<w:b/>"), '<w:outlineLvl w:val="0"/>')
    + para(run("大纲 2 级：适用范围", "<w:b/>"), '<w:ind w:leftChars="200" w:left="420"/><w:outlineLvl w:val="1"/>')
    + para(run("大纲 3 级：术语", "<w:b/>"), '<w:ind w:leftChars="400" w:left="840"/><w:outlineLvl w:val="2"/>')
    + para("正文文本级别的普通段落，不出现在导航窗格中。")
    + para(run("大纲 2 级：实施步骤", "<w:b/>"), '<w:ind w:leftChars="200" w:left="420"/><w:outlineLvl w:val="1"/>')
    + para(run("大纲 1 级：附录", "<w:b/>"), '<w:outlineLvl w:val="0"/>'),
}
