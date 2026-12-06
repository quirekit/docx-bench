"""C14 中文特殊排版：拼音指南、带圈字符、纵横混排、双行合一、合并字符与竖排。

C14-06 跨两页：第一页是横排节中的竖排文本框，第二页是整节竖排（tbRl）的最后一节。
"""
from helpers import field, instr_run
from ooxml import A4_SECT, para, run

SONG = '<w:rFonts w:ascii="宋体" w:eastAsia="宋体" w:hAnsi="宋体" w:hint="eastAsia"/>'
P_GAP = '<w:spacing w:after="200"/>'
RT_RPR = SONG + '<w:sz w:val="10"/>'


def ruby(base: str, reading: str) -> str:
    """Return one phonetic guide (pinyin) group as Word's pinyin guide writes it.

    @param base Base characters.
    @param reading Pinyin shown above the base.
    @returns w:r XML containing w:ruby.
    """
    return ('<w:r><w:ruby><w:rubyPr><w:rubyAlign w:val="center"/><w:hps w:val="10"/><w:hpsRaise w:val="20"/>'
            '<w:hpsBaseText w:val="21"/><w:lid w:val="zh-CN"/></w:rubyPr>'
            f'<w:rt>{run(reading, RT_RPR)}</w:rt>'
            f'<w:rubyBase>{run(base, SONG)}</w:rubyBase></w:ruby></w:r>')


def enclosed(char: str, shape: str, enlarge_shape: bool) -> str:
    """Return an enclosed character as Word writes it: an EQ \\o\\ac field.

    @param char Enclosed character.
    @param shape Enclosure character such as ○ □ △ ◇.
    @param enlarge_shape True for the enlarged-symbol style, False for the shrunk-text style.
    @returns Field run XML.
    """
    if enlarge_shape:
        shape_run = instr_run(shape, SONG + '<w:position w:val="-4"/><w:sz w:val="31"/>')
        char_run = instr_run(char, SONG)
    else:
        shape_run = instr_run(shape, SONG)
        char_run = instr_run(char, SONG + '<w:position w:val="3"/><w:sz w:val="14"/>')
    return field([instr_run("eq \\o\\ac(", SONG), shape_run, instr_run(",", SONG), char_run, instr_run(")", SONG)])


def combined(top: str, bottom: str) -> str:
    """Return combined characters as Word writes them: an EQ \\o\\ad field of two half-size lines.

    @param top First half of the characters.
    @param bottom Second half of the characters.
    @returns Field run XML.
    """
    half = SONG + '<w:sz w:val="10"/>'
    return field([instr_run("eq \\o\\ad(\\s\\up 5(", SONG), instr_run(top, half), instr_run("),\\s\\do 2(", SONG),
                  instr_run(bottom, half), instr_run("))", SONG)])


def vert_text_box(text: str) -> str:
    """Return an inline text box whose text flows vertically (eaVert).

    @param text Text inside the box.
    @returns w:r XML containing w:drawing.
    """
    cx, cy = 1800000, 2520000
    content = para(run(text), '<w:jc w:val="left"/>')
    return (
        '<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
        '<wp:docPr id="1" name="竖排文本框"/><wp:cNvGraphicFramePr/>'
        '<a:graphic><a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">'
        '<wps:wsp><wps:cNvSpPr txBox="1"/><wps:spPr>'
        f'<a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill>'
        '<a:ln w="6350"><a:solidFill><a:srgbClr val="000000"/></a:solidFill></a:ln></wps:spPr>'
        f'<wps:txbx><w:txbxContent>{content}</w:txbxContent></wps:txbx>'
        '<wps:bodyPr rot="0" vert="eaVert" wrap="square" lIns="91440" tIns="45720" rIns="91440" bIns="45720" '
        'anchor="t" anchorCtr="0"><a:noAutofit/></wps:bodyPr></wps:wsp>'
        '</a:graphicData></a:graphic></wp:inline></w:drawing></w:r>'
    )


def _tate(text: str, layout_id: int, compress: bool = False) -> str:
    """Return horizontal-in-vertical text.

    @param text Text rotated against the line direction.
    @param layout_id w:eastAsianLayout id.
    @param compress Whether to fit the text into one character width.
    @returns w:r XML.
    """
    extra = ' w:vertCompress="1"' if compress else ""
    return run(text, f'<w:eastAsianLayout w:id="{layout_id}" w:vert="1"{extra}/>')


VERTICAL_SECT = A4_SECT.replace('<w:docGrid', '<w:textDirection w:val="tbRl"/><w:docGrid')

PROBES = {
    "C14-01": "".join([
        para(ruby("拼", "pīn") + ruby("音", "yīn") + ruby("指", "zhǐ") + ruby("南", "nán") + run("：每个汉字上方标注拼音。"), P_GAP),
        para(ruby("长", "zhǎng") + ruby("大", "dà") + run("、") + ruby("银", "yín") + ruby("行", "háng")
             + run("、") + ruby("重", "chóng") + ruby("复", "fù") + run("：多音字按词标注。"), P_GAP),
        para(run("词组整体标注：") + ruby("饕餮", "tāo tiè") + run("。"), P_GAP),
    ]),
    "C14-02": "".join([
        para(run("缩小文字型：") + enclosed("1", "○", False) + enclosed("2", "○", False) + enclosed("甲", "○", False)
             + enclosed("乙", "□", False) + enclosed("丙", "△", False) + enclosed("丁", "◇", False), P_GAP),
        para(run("增大圈号型：") + enclosed("3", "○", True) + enclosed("优", "○", True) + enclosed("急", "□", True)
             + enclosed("秘", "◇", True), P_GAP),
        para(run("圈号应套住字符，字符居中，所在行行高不被明显撑开。"), P_GAP),
    ]),
    "C14-03": "".join([
        para(run("横排正文中的纵横混排：今天是") + _tate("12", 1) + run("月") + _tate("05", 2) + run("日，编号")
             + _tate("AB", 3) + run("。"), P_GAP),
        para(run("适应行宽（压缩到一个字宽）：数量") + _tate("2026", 4, True) + run("件。"), P_GAP),
        para(run("纵横混排主要用于竖排，竖排效果见 C14-06 第二页。"), P_GAP),
    ]),
    "C14-04": "".join([
        para(run("无括号：") + run("双行合一示例", '<w:eastAsianLayout w:id="11" w:combine="1"/>') + run("之后的正文。"), P_GAP),
        para(run("圆括号：") + run("上下两行合成一行", '<w:eastAsianLayout w:id="12" w:combine="1" w:combineBrackets="round"/>')
             + run("之后的正文。"), P_GAP),
        para(run("方括号：") + run("一二三四五六七八", '<w:eastAsianLayout w:id="13" w:combine="1" w:combineBrackets="square"/>')
             + run("之后的正文。"), P_GAP),
        para(run("花括号：") + run("ABCD双行", '<w:eastAsianLayout w:id="14" w:combine="1" w:combineBrackets="curly"/>')
             + run("之后的正文。"), P_GAP),
    ]),
    "C14-05": "".join([
        para(run("合并字符（两行各两个字，合占约一个字宽）：") + combined("示例", "单位") + run("。"), P_GAP),
        para(run("三字合并：") + combined("合并字", "符示例") + run("；与正文同一基线。"), P_GAP),
    ]),
    "C14-06": "".join([
        para(run("本探针跨 2 页：本页为横排节中的竖排文本框，下一页为整节竖排（文字方向 tbRl）。"), P_GAP),
        para(vert_text_box("文本框中的文字竖排，自上而下书写，满列后向左换列。")),
        para(run("文本框内文字应自上而下排列，列从右向左推进。"), P_GAP + A4_SECT),
        para(run("整节竖排：本节文字方向为自上而下、从右向左。") + run("日期为二〇二六年") + _tate("12", 21) + run("月")
             + _tate("5", 22) + run("日，数字应横向立在竖排行中。")),
        para(run("第二段竖排文字：标点符号应使用竖排字形，如逗号、句号位于字的右上方，引号变为直角引号「示例」。")),
        para(run("拉丁字母 Latin 与数字 123 在竖排中默认旋转九十度显示。")),
    ]),
}

SECT = VERTICAL_SECT
