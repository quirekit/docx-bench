"""C10 域与引用：复杂域写出 Word 会缓存的结果。

缓存页码按“每个探针恰好一页”推算：C10-01 在第 1 页，C10-08 在第 8 页，共 8 页。
目录、交叉引用、索引的缓存结果与这份页码表保持一致，Word 更新域后结果不应变化。
"""
import itertools

from drawingml import CM, color_png, image_rel, picture_run
from helpers import cell, field, table
from ooxml import SETTINGS as BASE_SETTINGS
from ooxml import para, run

_bm = itertools.count(1)

HEADINGS = [
    # (TOC bookmark, level, number, text, page)
    ("_Toc190000001", 1, "1", "概述", 1),
    ("_Toc190000002", 2, "1.1", "目的", 1),
    ("_Toc190000003", 2, "1.2", "范围", 1),
    ("_Toc190000004", 3, "1.2.1", "适用对象", 1),
    ("_Toc190000005", 1, "2", "数据与图表", 2),
    ("_Toc190000006", 2, "2.1", "示例表格", 2),
]
REF_SCOPE = "_Ref190000101"
REF_FIGURE = "_Ref190000102"
REF_TABLE = "_Ref190000103"
TEXT_WIDTH = 9026
HYPERLINK_RPR = '<w:rStyle w:val="Hyperlink"/>'


def bookmark(name: str, content: str) -> str:
    """Wrap runs in a bookmark.

    @param name Bookmark name.
    @param content Run XML.
    @returns Bookmark start, content and end.
    """
    i = next(_bm)
    return f'<w:bookmarkStart w:id="{i}" w:name="{name}"/>{content}<w:bookmarkEnd w:id="{i}"/>'


def heading(index: int, extra_bookmark: str = "") -> str:
    """Return a numbered heading paragraph carrying its TOC bookmark.

    @param index Index into HEADINGS.
    @param extra_bookmark Additional bookmark name, used by cross-references.
    @returns Paragraph XML.
    """
    toc, level, _, text, _ = HEADINGS[index]
    content = bookmark(toc, run(text))
    if extra_bookmark:
        content = bookmark(extra_bookmark, content)
    return para(content, style=f"Heading{level}")


def xe(term: str) -> str:
    """Return an index entry field.

    @param term Entry text; a colon separates the subentry.
    @returns Field runs without a result.
    """
    return field(f' XE "{term}" ')


def _toc() -> str:
    """Return the TOC field with cached hyperlinked entries and PAGEREF page numbers.

    @returns Paragraph XML from the first entry to the closing field end.
    """
    nr = "<w:noProof/>"
    hidden = "<w:noProof/><w:webHidden/>"
    out = para(run("目录", "<w:b/>"), '<w:jc w:val="center"/>', "TOCHeading")
    for i, (toc, level, number, text, page) in enumerate(HEADINGS):
        lead = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
                '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
                '<w:r><w:fldChar w:fldCharType="separate"/></w:r>') if i == 0 else ""
        pageref = (f'<w:r><w:rPr>{hidden}</w:rPr><w:tab/></w:r>'
                   f'<w:r><w:rPr>{hidden}</w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
                   f'<w:r><w:rPr>{hidden}</w:rPr><w:instrText xml:space="preserve"> PAGEREF {toc} \\h </w:instrText></w:r>'
                   f'<w:r><w:rPr>{hidden}</w:rPr><w:fldChar w:fldCharType="separate"/></w:r>'
                   + run(str(page), hidden)
                   + f'<w:r><w:rPr>{hidden}</w:rPr><w:fldChar w:fldCharType="end"/></w:r>')
        link = f'<w:hyperlink w:anchor="{toc}" w:history="1">{run(f"{number} {text}", HYPERLINK_RPR + nr)}{pageref}</w:hyperlink>'
        tabs = f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_WIDTH}"/></w:tabs><w:rPr><w:noProof/></w:rPr>'
        out += para(lead + link, tabs, f"TOC{level}")
    return out + para('<w:r><w:fldChar w:fldCharType="end"/></w:r>')


def caption(label: str, title: str, ref: str = "") -> str:
    """Return a chapter-numbered caption such as 图 1-1.

    @param label Caption label (图 or 表).
    @param title Caption text after the number.
    @param ref Bookmark name covering label and number, used by cross-references.
    @returns Paragraph XML.
    """
    chapter, seq = CAPTION_NUMBERS[(label, title)]
    number = (run(f"{label} ") + field(" STYLEREF 1 \\s ", str(chapter)) + run("-")
              + field(f" SEQ {label} \\* ARABIC \\s 1 ", str(seq)))
    if ref:
        number = bookmark(ref, number)
    keep = "<w:keepNext/>" if label == "表" else ""
    return para(number + run(f" {title}"), keep + '<w:jc w:val="center"/>', "Caption")


CAPTION_NUMBERS = {("图", "处理流程示意"): (1, 1), ("表", "材料清单"): (2, 1), ("表", "人员安排"): (2, 2),
                   ("表", "进度计划"): (2, 3)}


def _small_table(head: list[str], row: list[str]) -> str:
    """Return a two-row table.

    @param head Header cells.
    @param row Data cells.
    @returns Table XML.
    """
    w = TEXT_WIDTH // len(head)
    return table(["<w:tr>" + "".join(cell(c, w) for c in head) + "</w:tr>",
                  "<w:tr>" + "".join(cell(c, w) for c in row) + "</w:tr>"], [w] * len(head))


def _ref(code: str, result: str) -> str:
    """Return a cross-reference field.

    @param code Field code without surrounding spaces.
    @param result Cached result.
    @returns Field runs.
    """
    return field(f" {code} ", result)


def _field_rows(rows: list[tuple[str, str, str]]) -> str:
    """Return a table listing field codes next to the live field.

    @param rows (description, field code, cached result) triples.
    @returns Table XML.
    """
    widths = [2200, 4026, 2800]
    head = "<w:tr>" + "".join(cell(run(t, "<w:b/>"), w) for t, w in zip(["域", "域代码", "结果"], widths)) + "</w:tr>"
    body = "".join("<w:tr>" + cell(name, widths[0]) + cell(run(code, '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/>'), widths[1])
                   + cell(field(f" {code} ", result), widths[2]) + "</w:tr>" for name, code, result in rows)
    return table([head + body], widths)


def _index() -> str:
    """Return the INDEX field with cached entries sorted by pinyin.

    @returns Paragraph XML.
    """
    entries = [(1, "表格", "2, 6"), (1, "目录", "1"), (1, "书签", "4"), (1, "题注", "2"), (1, "域", "5"),
               (2, "计算域", "6"), (2, "邮件合并域", "7")]
    tabs = f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_WIDTH}"/></w:tabs>'
    out = ""
    for i, (level, term, pages) in enumerate(entries):
        lead = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
                '<w:r><w:instrText xml:space="preserve"> INDEX \\e "\t" \\z "2052" </w:instrText></w:r>'
                '<w:r><w:fldChar w:fldCharType="separate"/></w:r>') if i == 0 else ""
        out += para(lead + run(term) + "<w:r><w:tab/></w:r>" + run(pages), tabs, f"Index{level}")
    return out + para('<w:r><w:fldChar w:fldCharType="end"/></w:r>')


def _fill_lines(n: int) -> str:
    """Return filler prose of about n lines.

    @param n Approximate line count.
    @returns Text.
    """
    s = "超链接与书签需要在导出后保持可点击，书签位置与名称也要原样保留。"
    return (s * (n * 43 // len(s) + 1))[: n * 43]


MONO = '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/>'

PROBES = {
    "C10-01": _toc()
    + para("目录由 TOC 域生成，条目带超链接，页码由 PAGEREF 域给出；全文共 6 个标题，分布在第 1、2 页。", '<w:spacing w:before="240"/>')
    + heading(0) + para(run("本章说明探针文档的组织方式。") + xe("目录"))
    + heading(1) + para("检查目录条目的缩进层级、点状前导符与右对齐页码。")
    + heading(2, REF_SCOPE) + para("本节标题被 C10-03 交叉引用，引用内容包括编号、文字与页码。")
    + heading(3) + para("三级标题在目录中缩进两级。")
    + para("编辑要点：在本页末尾新增一个二级标题，更新目录后应出现新条目。"),
    "C10-02": para(picture_run("rIdImg1", 6 * CM, int(4.5 * CM), "流程示意"), '<w:keepNext/><w:jc w:val="center"/>')
    + caption("图", "处理流程示意", REF_FIGURE)
    + para(run("上图仍属于第 1 章，因此题注为图 1-1。题注由 STYLEREF 与 SEQ 域组成。") + xe("题注"))
    + heading(4) + heading(5)
    + caption("表", "材料清单") + _small_table(["名称", "数量"], ["钢材", "12 吨"])
    + caption("表", "人员安排") + _small_table(["岗位", "人数"], ["施工", "18"])
    + caption("表", "进度计划", REF_TABLE) + _small_table(["阶段", "工期"], ["主体", "45 天"])
    + para(run("本章三个表格的题注依次为表 2-1、表 2-2、表 2-3，编号按章节重新开始。") + xe("表格")),
    "C10-03": para(run("引用标题编号：详见第 ") + _ref(f"REF {REF_SCOPE} \\r \\h", "1.2") + run(" 节。"))
    + para(run("引用标题文字：第 1.2 节的标题是“") + _ref(f"REF {REF_SCOPE} \\h", "范围") + run("”。"))
    + para(run("引用标题页码：该标题位于第 ") + _ref(f"PAGEREF {REF_SCOPE} \\h", "1") + run(" 页。"))
    + para(run("引用图题注：处理流程见") + _ref(f"REF {REF_FIGURE} \\h", "图 1-1") + run("（第 ")
           + _ref(f"PAGEREF {REF_FIGURE} \\h", "2") + run(" 页）。"))
    + para(run("引用表题注：进度安排见") + _ref(f"REF {REF_TABLE} \\h", "表 2-3") + run("（第 ")
           + _ref(f"PAGEREF {REF_TABLE} \\h", "2") + run(" 页）。"))
    + para("所有引用均为 REF 或 PAGEREF 域并带 \\h 开关，按住 Ctrl 单击应跳转到被引用位置。"),
    "C10-04": para(run("外部超链接：")
                   + f'<w:hyperlink r:id="rIdLink1" w:history="1">{run("https://example.com/", HYPERLINK_RPR)}</w:hyperlink>')
    + para(run("带屏幕提示的超链接：")
           + f'<w:hyperlink r:id="rIdLink2" w:tooltip="打开示例文档页" w:history="1">{run("示例文档", HYPERLINK_RPR)}</w:hyperlink>')
    + para(run("以 HYPERLINK 域写出的超链接：") + field(' HYPERLINK "https://example.org/guide" ', "https://example.org/guide", HYPERLINK_RPR))
    + para(run("指向本文书签的内部链接：")
           + f'<w:hyperlink w:anchor="示例书签" w:history="1">{run("跳到本页下方的书签", HYPERLINK_RPR)}</w:hyperlink>')
    + para(run("指向其他页标题的内部链接：")
           + f'<w:hyperlink w:anchor="{HEADINGS[0][0]}" w:history="1">{run("返回第 1 章", HYPERLINK_RPR)}</w:hyperlink>')
    + para(_fill_lines(8))
    + para(run("下一句被名为“示例书签”的书签包围：") + bookmark("示例书签", run("这里是书签的位置。")) + xe("书签"))
    + para(run("这里有一个空书签（插入点书签）：") + bookmark("插入点书签", "") + run("。")),
    "C10-05": para(run("下表“结果”列是实时域，其余两列是说明文字。") + xe("域"))
    + _field_rows([
        ("当前日期", "DATE \\@ \"yyyy'年'M'月'd'日'\"", "2026年1月15日"),
        ("当前时间", "TIME \\@ \"HH:mm\"", "09:00"),
        ("创建日期", "CREATEDATE \\@ \"yyyy-MM-dd\"", "2026-01-15"),
        ("当前页码", "PAGE", "5"),
        ("总页数", "NUMPAGES", "8"),
        ("标题属性", "TITLE", "域与引用探针"),
        ("主题属性", "SUBJECT", "DOCX 兼容性测评"),
        ("作者属性", "AUTHOR", "docx-bench"),
        ("关键词属性", "KEYWORDS", "域; 引用"),
        ("文件名", "FILENAME", "C10-域与引用.docx"),
        ("文档变量", "DOCVARIABLE ProjectCode", "QK-2026-001"),
    ])
    + para("说明：日期与时间域在 Word 中会随当前时间刷新，比较时只核对格式；其余结果来自文档属性与文档变量。",
           '<w:spacing w:before="240"/>'),
    "C10-06": para(run("算式域：3×4+5 = ") + field(" = 3*4+5 ", "17") + run("；带数字格式：1250.5×6% = ")
                   + field(' = 1250.5*0.06 \\# "#,##0.00" ', "75.03") + run("。") + xe("域:计算域"))
    + table(["<w:tr>" + cell(run("项目", "<w:b/>"), 4513) + cell(run("金额", "<w:b/>"), 4513) + "</w:tr>"]
            + ["<w:tr>" + cell(a, 4513) + cell(para(run(b) if not b.startswith("<") else b, '<w:jc w:val="right"/>'), 4513) + "</w:tr>"
               for a, b in [("材料", "1200"), ("人工", "850"), ("运输", "300"),
                            ("合计（SUM(ABOVE)）", field(" =SUM(ABOVE) ", "2350")),
                            ("平均（AVERAGE(B2:B4)）", field(' =AVERAGE(B2:B4) \\# "0.00" ', "783.33"))]], [4513, 4513])
    + para(run("嵌套 IF 域：2+2 大于 3 吗？") + field([" IF ", field(" = 2+2 ", "4"), ' > 3 "条件成立" "条件不成立" '], "条件成立")
           + run("。文本比较：") + field(' IF "甲" = "乙" "相同" "不同" ', "不同") + run("。") + xe("表格"), '<w:spacing w:before="240"/>')
    + para(run("域代码示例：", "<w:b/>") + run('{ IF { = 2+2 } > 3 "条件成立" "条件不成立" }', MONO)),
    "C10-07": para(run("以下是邮件合并主文档，尚未连接数据源，合并域显示为带书名号的域名。") + xe("域:邮件合并域"))
    + para(field(" MERGEFIELD 收件人 ", "«收件人»") + field([" IF ", field(" MERGEFIELD 性别 ", "«性别»"), ' = "女" "女士" "先生" '], "先生")
           + run("：") , '<w:spacing w:before="240"/>')
    + para(run("您好！您于 ") + field(" MERGEFIELD 下单日期 \\@ \"yyyy'年'M'月'd'日'\" ", "«下单日期»") + run(" 提交的订单金额为 ")
           + field(' MERGEFIELD 金额 \\# "#,##0.00" ', "«金额»") + run(" 元，预计于 ")
           + field(" MERGEFIELD 送达城市 ", "«送达城市»") + run(" 送达。"), '<w:ind w:firstLine="420"/>')
    + para(run("此致"), '<w:ind w:firstLine="420"/>') + para(run("客户服务部"), '<w:jc w:val="right"/>')
    + para(run("域代码示例：", "<w:b/>") + run('{ MERGEFIELD 金额 \\# "#,##0.00" }', MONO), '<w:spacing w:before="240"/>'),
    "C10-08": para("索引由前几页的 XE 域收集，INDEX 域按拼音排序，页码右对齐并带点状前导符；“域”下有两个二级条目。")
    + _index()
    + para("编辑要点：在任一页新增 XE 域后更新索引，新条目应按顺序插入。", '<w:spacing w:before="240"/>'),
}


def _ilvl(level: int) -> str:
    """Return the list level element of a heading style.

    @param level Heading level.
    @returns w:ilvl XML, empty for level 1.
    """
    return "" if level == 1 else f'<w:ilvl w:val="{level - 1}"/>'


HEADING_STYLES = "".join(
    f'<w:style w:type="paragraph" w:styleId="Heading{n}"><w:name w:val="heading {n}"/><w:basedOn w:val="Normal"/>'
    f'<w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/><w:numPr>{_ilvl(n)}'
    f'<w:numId w:val="1"/></w:numPr><w:spacing w:before="{240 - 40 * n}" w:after="{120 - 20 * n}"/><w:outlineLvl w:val="{n - 1}"/></w:pPr>'
    f'<w:rPr><w:rFonts w:eastAsia="黑体"/><w:b/><w:sz w:val="{32 - 4 * n}"/><w:szCs w:val="{32 - 4 * n}"/></w:rPr></w:style>'
    for n in (1, 2, 3))
TOC_STYLES = "".join(
    f'<w:style w:type="paragraph" w:styleId="TOC{n}"><w:name w:val="toc {n}"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
    f'<w:uiPriority w:val="39"/><w:unhideWhenUsed/><w:pPr><w:ind w:leftChars="{200 * (n - 1)}" w:left="{420 * (n - 1)}"/></w:pPr></w:style>'
    for n in (1, 2, 3))
INDEX_STYLES = "".join(
    f'<w:style w:type="paragraph" w:styleId="Index{n}"><w:name w:val="index {n}"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
    f'<w:uiPriority w:val="99"/><w:unhideWhenUsed/><w:pPr><w:ind w:leftChars="{200 * (n - 1)}" w:left="{420 * (n - 1)}"/></w:pPr></w:style>'
    for n in (1, 2))
STYLES = (HEADING_STYLES + TOC_STYLES + INDEX_STYLES
          + '<w:style w:type="paragraph" w:styleId="TOCHeading"><w:name w:val="TOC Heading"/><w:basedOn w:val="Normal"/>'
            '<w:next w:val="Normal"/><w:uiPriority w:val="39"/><w:unhideWhenUsed/><w:qFormat/><w:pPr><w:spacing w:after="120"/></w:pPr>'
            '<w:rPr><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr></w:style>'
            '<w:style w:type="paragraph" w:styleId="Caption"><w:name w:val="caption"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
            '<w:uiPriority w:val="35"/><w:unhideWhenUsed/><w:qFormat/><w:pPr><w:spacing w:before="60" w:after="120"/></w:pPr>'
            '<w:rPr><w:rFonts w:eastAsia="黑体"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr></w:style>'
            '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:basedOn w:val="DefaultParagraphFont"/>'
            '<w:uiPriority w:val="99"/><w:unhideWhenUsed/><w:rPr><w:color w:val="0563C1" w:themeColor="hyperlink"/><w:u w:val="single"/></w:rPr></w:style>')

NUMBERING = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="multilevel"/>'
    + "".join(f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:pStyle w:val="Heading{i + 1}"/>'
              f'<w:suff w:val="space"/><w:lvlText w:val="{".".join(f"%{k + 1}" for k in range(i + 1))}"/><w:lvlJc w:val="left"/>'
              '<w:pPr><w:ind w:left="0" w:firstLine="0"/></w:pPr></w:lvl>' for i in range(3))
    + '</w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>')

SETTINGS = BASE_SETTINGS.replace(
    "</w:compat>", '</w:compat><w:docVars><w:docVar w:name="ProjectCode" w:val="QK-2026-001"/></w:docVars>')

CORE = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        '<dc:title>域与引用探针</dc:title><dc:subject>DOCX 兼容性测评</dc:subject><dc:creator>docx-bench</dc:creator>'
        '<cp:keywords>域; 引用</cp:keywords><cp:lastModifiedBy>docx-bench</cp:lastModifiedBy>'
        '<dcterms:created xsi:type="dcterms:W3CDTF">2026-01-15T09:00:00Z</dcterms:created>'
        '<dcterms:modified xsi:type="dcterms:W3CDTF">2026-01-15T09:00:00Z</dcterms:modified></cp:coreProperties>')

PARTS = {"word/media/image1.png": color_png("1", (90, 140, 200)), "docProps/core.xml": CORE.encode()}
RELS = (image_rel("rIdImg1", "media/image1.png")
        + '<Relationship Id="rIdLink1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" '
          'Target="https://example.com/" TargetMode="External"/>'
        + '<Relationship Id="rIdLink2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" '
          'Target="https://example.com/docs" TargetMode="External"/>')
PACKAGE_RELS = ('<Relationship Id="rIdCore" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" '
                'Target="docProps/core.xml"/>')
CONTENT_TYPES = [("/docProps/core.xml", "application/vnd.openxmlformats-package.core-properties+xml")]
