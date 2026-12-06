"""C06 页眉页脚与页码：每个探针自成一节；文档开启奇偶页不同，各节都给出偶数页页眉页脚。"""
from drawingml import CM, URI_PIC, anchor, color_png, drawing, graphic, image_rel, inline, pic, position
from helpers import field
from ooxml import para, run
from sections import HF_STYLES, TABLE_STYLES, Package, end_section, ref, sect_pr, settings_with, tbl, tc, tr

TEXT = "页眉页脚属于节：每一节可以有首页、奇数页与偶数页三套页眉页脚，未定义的沿用上一节（链接到前一节）。"
BREAK = '<w:r><w:br w:type="page"/></w:r>'
TOTAL_PAGES = "14"

pkg = Package()


def hdr(text: str, jc: str = "", ppr: str = "") -> str:
    """Return a header paragraph.

    @param text Plain text or run XML.
    @param jc Alignment overriding the Header style.
    @param ppr Other paragraph properties before the alignment.
    @returns Paragraph XML.
    """
    return para(text, ppr + (f'<w:jc w:val="{jc}"/>' if jc else ""), "Header")


def ftr(content: str, jc: str = "center", ppr: str = "") -> str:
    """Return a footer paragraph.

    @param content Plain text or run XML.
    @param jc Alignment.
    @param ppr Other paragraph properties before the alignment.
    @returns Paragraph XML.
    """
    return para(content, ppr + f'<w:jc w:val="{jc}"/>', "Footer")


def page(result: str) -> str:
    """Return a PAGE field.

    @param result Cached page number.
    @returns Run XML.
    """
    return field(" PAGE   \\* MERGEFORMAT ", result)


def pair(kind: str, default: str, even: str | None = None, first: str | None = None, rels: str = "") -> str:
    """Register the stories of one section and return their references.

    @param kind header or footer.
    @param default Odd-page story body.
    @param even Even-page story body; defaults to the odd-page content.
    @param first First-page story body, when the section has a distinct first page.
    @param rels Relationship elements shared by the odd and even stories.
    @returns Reference XML.
    """
    out = (ref(kind, "even", pkg.story(kind, even or default, rels))
           + ref(kind, "default", pkg.story(kind, default, rels)))
    return out + (ref(kind, "first", pkg.story(kind, first)) if first is not None else "")


def refs(headers: str, footers: str = "") -> str:
    """Return header references followed by footer references, as Word orders them.

    @param headers Header reference XML.
    @param footers Footer reference XML.
    @returns Reference XML.
    """
    return headers + footers


LOGO = image_rel("rIdHeaderLogo", "media/header-logo.png")
FLOAT = image_rel("rIdHeaderFloat", "media/header-float.png")
HEADER_TABLE = tbl([tr([tc("文档编号", 1600), tc("QK-PROBE-006", 2400)]), tr([tc("密级", 1600), tc("公开", 2400)])],
                   [1600, 2400], '<w:jc w:val="right"/>')


def rich_header() -> str:
    """Return a header with an inline picture, a table and a floating picture.

    @returns Block XML of the header story.
    """
    logo = inline(graphic(URI_PIC, pic("rIdHeaderLogo", CM, CM, "header-logo.png")), CM, CM, "页眉图片 1")
    size = int(1.6 * CM)
    floating = anchor(graphic(URI_PIC, pic("rIdHeaderFloat", size, size, "header-float.png")), size, size,
                      "页眉浮动图片 2", position("page", int(18 * CM)), position("page", int(0.6 * CM)), "none")
    return (hdr(drawing(logo) + run("  嵌入图片与表格的页眉"), "left") + HEADER_TABLE
            + hdr(drawing(floating) + run("浮动图片锚定在本段，位于页面右上角。"), "left"))


S1 = sect_pr(refs=refs(pair("header", hdr("C06-01 非首页页眉"), first=hdr("C06-01 首页页眉：仅本节第一页显示"))), title_pg=True)
S2 = sect_pr(refs=refs(pair("header", hdr("C06-02 奇数页页眉（右对齐）", "right"), hdr("C06-02 偶数页页眉（左对齐）", "left")),
                       pair("footer", ftr(run("奇数页页脚 第 ") + page("1") + run(" 页"), "right"),
                            ftr(run("偶数页页脚 第 ") + page("2") + run(" 页"), "left"))),
             pg_num='<w:pgNumType w:start="1"/>')
S3 = sect_pr(refs=refs(pair("header", hdr("C06-03 第一节页眉（第二节链接到本节）")),
                       pair("footer", ftr("C06-03 第一节页脚"))))
S4 = sect_pr(refs=pair("footer", ftr("C06-03 第二节页脚（已断开与前一节的链接）")))
S5 = sect_pr(refs=refs(pair("header", hdr("C06-04 前言")), pair("footer", ftr(page("I")))),
             pg_num='<w:pgNumType w:fmt="upperRoman" w:start="1"/>')
S6 = sect_pr(refs=refs(pair("header", hdr("C06-04 正文")), pair("footer", ftr(run("- ") + page("1") + run(" -")))),
             pg_num='<w:pgNumType w:start="1"/>')
S7 = sect_pr(refs=refs(pair("header", hdr("C06-05 页码域")),
                       pair("footer", ftr(run("第 ") + page("3") + run(" 页 共 ") + field(" NUMPAGES   \\* MERGEFORMAT ", TOTAL_PAGES)
                                          + run(" 页；本节共 ") + field(" SECTIONPAGES   \\* MERGEFORMAT ", "2") + run(" 页")))))
S8 = sect_pr(refs=refs(pair("header", rich_header(), rich_header(), rels=LOGO + FLOAT), pair("footer", ftr("C06-06 页脚"))))
RULE = '<w:pBdr><w:{side} w:val="{val}" w:sz="{sz}" w:space="1" w:color="1F3864"/></w:pBdr>'
SECT = sect_pr(refs=refs(pair("header", hdr("C06-07 页眉距边界 1 cm，下边框为双线",
                                            ppr=RULE.format(side="bottom", val="double", sz=6))),
                         pair("footer", ftr("C06-07 页脚距边界 1 cm，上边框为单线",
                                            ppr=RULE.format(side="top", val="single", sz=4)))),
               header=567, footer=567)

PARTS = {**pkg.parts, "word/media/header-logo.png": color_png("A", (200, 90, 60), 120, 120),
         "word/media/header-float.png": color_png("B", (60, 150, 90), 120, 120)}
RELS = "".join(pkg.rels)
CONTENT_TYPES = pkg.content_types
STYLES = HF_STYLES + TABLE_STYLES
SETTINGS = settings_with(tail="<w:evenAndOddHeaders/>")


def _page2(text: str, sect: str) -> str:
    """Return a page-break paragraph that closes the section on the following page.

    @param text Text of the following page.
    @param sect Section properties.
    @returns Paragraph XML.
    """
    return end_section(BREAK + run(text), sect)


PROBES = {
    "C06-01": para("本探针跨 2 页。本节勾选“首页不同”：本页页眉为“首页页眉”，页脚为空；下一页显示“非首页页眉”。")
    + para(TEXT) + _page2("第 2 页：应显示“C06-01 非首页页眉”。", S1),
    "C06-02": para("本探针跨 2 页。文档勾选“奇偶页不同”，本节页码从 1 开始：本页为奇数页，页眉页脚右对齐；下一页为偶数页，左对齐。")
    + _page2("第 2 页（偶数页）：页眉页脚应左对齐。", S2),
    "C06-03": para("本探针跨 2 页。本页为第一节，页眉页脚都由本节定义。")
    + end_section("下一页为第二节：页眉“链接到前一节”，与本页相同；页脚断开链接，内容不同。", S3)
    + end_section("第二节：页眉沿用第一节，页脚为本节自己的内容。", S4),
    "C06-04": para("本探针跨 4 页。第一节为前言，页码格式为大写罗马数字，从 I 开始；第二节为正文，页码从 1 开始，样式为“- 1 -”。")
    + _page2("前言第 2 页：页脚应为 II。", S5)
    + para("正文第 1 页：页脚应为“- 1 -”。") + _page2("正文第 2 页：页脚应为“- 2 -”。", S6),
    "C06-05": para(f"本探针跨 2 页。页脚为“第 X 页 共 Y 页；本节共 Z 页”：X 为 PAGE，接续上一节为 3、4；"
                   f"Y 为 NUMPAGES，即整篇文档总页数 {TOTAL_PAGES}，不受页码重新起始影响；Z 为 SECTIONPAGES，等于 2。")
    + _page2("第 2 页：页脚应为“第 4 页 共 14 页；本节共 2 页”。", S7),
    "C06-06": para("页眉中依次包含：嵌入型图片（红色方块 A）与文字、右对齐的 2 × 2 表格、锚定在页面右上角的浮动图片（绿色方块 B）。")
    + para(TEXT) + end_section(TEXT, S8),
    "C06-07": para("本节页眉与页脚距页面边界均为 1 cm（默认分别为 1.5 cm 与 1.75 cm）。页眉段落有深蓝色双线下边框，页脚段落有单线上边框。")
    + para(TEXT),
}
