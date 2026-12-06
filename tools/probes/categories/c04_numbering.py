"""C04 编号与列表：多级列表、中文编号、标题编号、继续与重新编号、正规形式、项目符号与编号后分隔。"""
from drawingml import IMAGE_REL
from helpers import Canvas
from ooxml import W_NS, para, run

LONG = "列表项正文较长时会折行，折行后的文字应与编号后的文字起点对齐，而不是回到编号下方。"


def _lvl(ilvl: int, fmt: str, text: str, left: int, hanging: int, *, suff: str = "", is_lgl: bool = False,
         pstyle: str = "", pic: int | None = None, tab: int | None = None, rpr: str = "") -> str:
    """Return one numbering level.

    @param ilvl Level index.
    @param fmt Number format.
    @param text Level text.
    @param left Left indent in twips.
    @param hanging Hanging indent in twips.
    @param suff Suffix after the number (tab is the default and omitted).
    @param is_lgl Whether lower levels display as Arabic numerals.
    @param pstyle Linked paragraph style id.
    @param pic Picture bullet id.
    @param tab Position of the tab stop after the number.
    @param rpr Run properties of the number.
    @returns w:lvl XML.
    """
    tabs = f'<w:tabs><w:tab w:val="num" w:pos="{tab}"/></w:tabs>' if tab else ""
    return (f'<w:lvl w:ilvl="{ilvl}"><w:start w:val="1"/><w:numFmt w:val="{fmt}"/>'
            + (f'<w:pStyle w:val="{pstyle}"/>' if pstyle else "") + ("<w:isLgl/>" if is_lgl else "")
            + (f'<w:suff w:val="{suff}"/>' if suff else "") + f'<w:lvlText w:val="{text}"/>'
            + (f'<w:lvlPicBulletId w:val="{pic}"/>' if pic is not None else "")
            + f'<w:lvlJc w:val="left"/><w:pPr>{tabs}<w:ind w:left="{left}" w:hanging="{hanging}"/></w:pPr>'
            + (f"<w:rPr>{rpr}</w:rPr>" if rpr else "") + "</w:lvl>")


def _abstract(aid: int, levels: list[str], multi: str = "multilevel") -> str:
    """Return an abstract numbering definition padded to Word's nine levels.

    @param aid Abstract numbering id.
    @param levels Levels starting at 0.
    @param multi multilevel or hybridMultilevel.
    @returns w:abstractNum XML.
    """
    pad = [_lvl(i, "decimal", f"%{i + 1}.", 420 * (i + 1), 420) for i in range(len(levels), 9)]
    return (f'<w:abstractNum w:abstractNumId="{aid}"><w:nsid w:val="{0x5A3C1000 + aid:08X}"/>'
            f'<w:multiLevelType w:val="{multi}"/><w:tmpl w:val="{0x6B2E2000 + aid:08X}"/>{"".join(levels + pad)}</w:abstractNum>')


def _num(nid: int, aid: int, start: int | None = None) -> str:
    """Return a numbering instance.

    @param nid Numbering id referenced by paragraphs.
    @param aid Abstract numbering id.
    @param start Restart value of level 0, when the instance restarts numbering.
    @returns w:num XML.
    """
    override = (f'<w:lvlOverride w:ilvl="0"><w:startOverride w:val="{start}"/></w:lvlOverride>' if start is not None else "")
    return f'<w:num w:numId="{nid}"><w:abstractNumId w:val="{aid}"/>{override}</w:num>'


def item(text: str, nid: int, ilvl: int = 0) -> str:
    """Return a numbered paragraph.

    @param text Item text.
    @param nid Numbering id.
    @param ilvl Level index.
    @returns Paragraph XML.
    """
    return para(text, f'<w:numPr><w:ilvl w:val="{ilvl}"/><w:numId w:val="{nid}"/></w:numPr>')


SYMBOL = '<w:rFonts w:ascii="Symbol" w:hAnsi="Symbol" w:hint="default"/>'
WINGDINGS = '<w:rFonts w:ascii="Wingdings" w:hAnsi="Wingdings" w:hint="default"/>'

PIC_BULLET = ('<w:numPicBullet w:numPicBulletId="0"><w:pict><v:shape id="_x0000_i1025" type="#_x0000_t75" '
              'style="width:9pt;height:9pt" o:bullet="t"><v:imagedata r:id="rIdPicBullet" o:title=""/></v:shape></w:pict>'
              '</w:numPicBullet>')

ABSTRACTS = [
    _abstract(0, [_lvl(0, "decimal", "%1", 425, 425), _lvl(1, "decimal", "%1.%2", 992, 567),
                  _lvl(2, "decimal", "%1.%2.%3", 1418, 709)]),
    _abstract(1, [_lvl(0, "chineseCounting", "%1、", 420, 420), _lvl(1, "chineseCounting", "（%2）", 840, 420),
                  _lvl(2, "decimal", "%3.", 1260, 420), _lvl(3, "decimal", "（%4）", 1680, 420),
                  _lvl(4, "decimalEnclosedCircleChinese", "%5", 2100, 420)]),
    _abstract(2, [_lvl(0, "decimal", "第%1章", 0, 0, suff="space", pstyle="Heading1"),
                  _lvl(1, "decimal", "%1.%2", 0, 0, suff="space", pstyle="Heading2")]),
    _abstract(3, [_lvl(0, "decimal", "%1.", 420, 420)], "hybridMultilevel"),
    _abstract(4, [_lvl(0, "chineseCounting", "第%1部分", 0, 0, suff="space"),
                  _lvl(1, "decimal", "%1.%2", 567, 567, is_lgl=True),
                  _lvl(2, "decimal", "%1.%2.%3", 1134, 567)]),
    _abstract(5, [_lvl(0, "bullet", "", 420, 420, rpr=SYMBOL), _lvl(1, "bullet", "", 840, 420, rpr=WINGDINGS),
                  _lvl(2, "bullet", "", 1260, 420, rpr=WINGDINGS), _lvl(3, "bullet", "", 1680, 420, rpr=WINGDINGS),
                  _lvl(4, "bullet", "●", 2100, 420, rpr='<w:rFonts w:hint="eastAsia"/>')], "hybridMultilevel"),
    _abstract(6, [_lvl(0, "bullet", "", 420, 420, pic=0, rpr=SYMBOL)], "hybridMultilevel"),
    _abstract(7, [_lvl(0, "decimal", "%1.", 840, 840)], "hybridMultilevel"),
    _abstract(8, [_lvl(0, "decimal", "%1.", 1260, 1260, tab=840)], "hybridMultilevel"),
    _abstract(9, [_lvl(0, "decimal", "%1.", 840, 840, suff="space")], "hybridMultilevel"),
    _abstract(10, [_lvl(0, "decimal", "%1.", 840, 840, suff="nothing")], "hybridMultilevel"),
]
NUMS = [_num(1, 0), _num(2, 1), _num(3, 2), _num(4, 3), _num(5, 3, 1), _num(6, 3, 10), _num(7, 4), _num(8, 5),
        _num(9, 6), _num(10, 7), _num(11, 8), _num(12, 9), _num(13, 10)]

NUMBERING = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering {W_NS}>'
             f'{PIC_BULLET}{"".join(ABSTRACTS)}{"".join(NUMS)}</w:numbering>')


def _bullet_png() -> bytes:
    """Render the picture bullet: a blue square with a white centre.

    @returns PNG bytes.
    """
    c = Canvas(24, 24)
    c.rect(0, 0, 24, 24, (46, 116, 181))
    c.rect(8, 8, 8, 8, (255, 255, 255))
    return c.png()


PARTS = {
    "word/_rels/numbering.xml.rels": (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        f'<Relationship Id="rIdPicBullet" Type="{IMAGE_REL}" Target="media/bullet1.png"/></Relationships>').encode(),
    "word/media/bullet1.png": _bullet_png(),
}

STYLES = (
    '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/>'
    '<w:next w:val="Normal"/><w:uiPriority w:val="9"/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/>'
    '<w:numPr><w:numId w:val="3"/></w:numPr><w:spacing w:before="240" w:after="120"/><w:outlineLvl w:val="0"/></w:pPr>'
    '<w:rPr><w:rFonts w:eastAsia="黑体"/><w:b/><w:bCs/><w:kern w:val="44"/><w:sz w:val="32"/><w:szCs w:val="32"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/>'
    '<w:next w:val="Normal"/><w:uiPriority w:val="9"/><w:unhideWhenUsed/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/>'
    '<w:numPr><w:ilvl w:val="1"/><w:numId w:val="3"/></w:numPr><w:spacing w:before="120" w:after="60"/>'
    '<w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:rFonts w:eastAsia="黑体"/><w:b/><w:bCs/><w:sz w:val="24"/><w:szCs w:val="24"/>'
    '</w:rPr></w:style>'
)


def _note(text: str) -> str:
    """Return a grey explanatory paragraph.

    @param text Explanation.
    @returns Paragraph XML.
    """
    return para(run(text, '<w:color w:val="7F7F7F"/><w:sz w:val="18"/>'), '<w:spacing w:before="120"/>')


PROBES = {
    "C04-01": item("第一章 总述", 1) + item("适用范围", 1, 1) + item("术语", 1, 2) + item("缩略语", 1, 2)
    + item("引用文件", 1, 1) + item("第二章 要求", 1) + item("一般要求", 1, 1) + item("性能", 1, 2) + item("第三章 检验", 1),
    "C04-02": item("总则", 2) + item("目的", 2, 1) + item("依据", 2, 1) + item("第三级条目", 2, 2) + item("第三级条目", 2, 2)
    + item("第四级条目", 2, 3) + item("第四级条目", 2, 3) + item("第五级条目", 2, 4) + item("第五级条目", 2, 4)
    + item("职责", 2) + item("目的", 2, 1),
    "C04-03": _note("“标题 1”“标题 2”样式链接到多级列表：第 N 章 / N.M，编号随标题自动生成。")
    + para("概述", style="Heading1") + para("背景", style="Heading2") + para("目标", style="Heading2")
    + para("标题之间的正文段落不参与编号。") + para("方案", style="Heading1") + para("架构", style="Heading2")
    + para("接口", style="Heading2") + para("实施", style="Heading1"),
    "C04-04": item("列表 A 第一项", 4) + item("列表 A 第二项", 4) + item("列表 A 第三项", 4)
    + _note("中间插入的普通段落。下面两项与上面属于同一列表实例，继续编号。")
    + item("继续编号：应为 4", 4) + item("继续编号：应为 5", 4)
    + _note("下面两项使用同一列表定义的新实例，并设置“重新开始于 1”。")
    + item("重新开始：应为 1", 5) + item("重新开始：应为 2", 5)
    + _note("下面两项设置起始编号值为 10。")
    + item("设置编号值：应为 10", 6) + item("设置编号值：应为 11", 6),
    "C04-05": _note("第一级为中文“第一部分”；第二级勾选“正规形式编号”，引用的第一级显示为阿拉伯数字；第三级未勾选，作为对照。")
    + item("概况", 7) + item("第二级：应显示 1.1", 7, 1) + item("第三级：未勾选正规形式，显示“一.1.1”", 7, 2)
    + item("第二级：应显示 1.2", 7, 1) + item("细则", 7) + item("第二级：应显示 2.1", 7, 1),
    "C04-06": _note("符号字体项目符号：Symbol 圆点、Wingdings 箭头、方块、对勾，以及宋体实心圆。")
    + item("Symbol 字体圆点", 8) + item("Wingdings 箭头", 8, 1) + item("Wingdings 方块", 8, 2)
    + item("Wingdings 对勾", 8, 3) + item("普通字符 ●", 8, 4) + item("回到第一级", 8)
    + _note("图片项目符号：蓝色方块图片，9 磅。") + item("图片项目符号第一项", 9) + item("图片项目符号第二项", 9),
    "C04-07": _note("编号后为制表符（默认，制表位与悬挂缩进同在 42 磅）。") + item(LONG, 10) + item(LONG, 10)
    + _note("编号后为制表符，单独设置制表位 42 磅，悬挂缩进 63 磅：首行文字在 42 磅处开始，折行在 63 磅处对齐。")
    + item(LONG, 11) + item(LONG, 11)
    + _note("编号后为空格。") + item(LONG, 12) + item(LONG, 12)
    + _note("编号后无分隔字符，文字紧接编号。") + item(LONG, 13) + item(LONG, 13),
}
