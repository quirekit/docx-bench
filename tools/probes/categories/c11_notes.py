"""C11 脚注与尾注：四个探针分属四个节，借节属性表达各自的编号格式、重新编号与尾注位置。

节划分：C11-01 为第 1 节（带圈数字、每页重新编号）；C11-02、C11-03、C11-04 各自一节（阿拉伯数字、每节重新编号），
后三节为连续分节符，探针标题自带段前分页。文档设置把尾注放在节末，所以 C11-03 的尾注紧随该节正文，
最后一节的尾注同时也是文档末尾注。
"""
import itertools

from ooxml import SETTINGS as BASE_SETTINGS
from ooxml import W_NS, para, run

_fn = itertools.count(2)
_en = itertools.count(1)
FOOTNOTES: list[str] = []
ENDNOTES: list[str] = []

PROSE = ("脚注排在引用它的那一页底部，正文可用高度因此减少；排版引擎需要在分页时同时考虑正文行与脚注行。"
         "这段文字只用来占据版面，方便观察脚注出现的位置。")


def _fill(chars: int) -> str:
    """Return filler prose of roughly the requested length.

    @param chars Approximate number of characters.
    @returns Text.
    """
    return (PROSE * (chars // len(PROSE) + 1))[:chars]


def _note_body(kind: str, nid: int, text: str) -> str:
    """Return one footnote or endnote.

    @param kind footnote or endnote.
    @param nid Note id.
    @param text Note text; blank lines separate paragraphs.
    @returns w:footnote or w:endnote XML.
    """
    style = "FootnoteText" if kind == "footnote" else "EndnoteText"
    ref = "FootnoteReference" if kind == "footnote" else "EndnoteReference"
    paras = text.split("\n\n")
    first = para(f'<w:r><w:rPr><w:rStyle w:val="{ref}"/></w:rPr><w:{kind}Ref/></w:r>' + run(" " + paras[0]), style=style)
    rest = "".join(para(p, style=style) for p in paras[1:])
    return f'<w:{kind} w:id="{nid}">{first}{rest}</w:{kind}>'


def fn(text: str) -> str:
    """Register a footnote and return its reference run.

    @param text Footnote text.
    @returns w:r XML.
    """
    nid = next(_fn)
    FOOTNOTES.append(_note_body("footnote", nid, text))
    return f'<w:r><w:rPr><w:rStyle w:val="FootnoteReference"/></w:rPr><w:footnoteReference w:id="{nid}"/></w:r>'


def en(text: str) -> str:
    """Register an endnote and return its reference run.

    @param text Endnote text.
    @returns w:r XML.
    """
    nid = next(_en)
    ENDNOTES.append(_note_body("endnote", nid, text))
    return f'<w:r><w:rPr><w:rStyle w:val="EndnoteReference"/></w:rPr><w:endnoteReference w:id="{nid}"/></w:r>'


def sect(foot_fmt: str, foot_restart: str, continuous: bool) -> str:
    """Return A4 section properties with note numbering.

    @param foot_fmt Footnote number format.
    @param foot_restart Footnote restart rule (continuous, eachSect, eachPage).
    @param continuous Whether the section starts on the same page.
    @returns w:sectPr XML.
    """
    kind = '<w:type w:val="continuous"/>' if continuous else ""
    return (f'<w:sectPr><w:footnotePr><w:numFmt w:val="{foot_fmt}"/><w:numRestart w:val="{foot_restart}"/></w:footnotePr>'
            '<w:endnotePr><w:numFmt w:val="lowerRoman"/></w:endnotePr>'
            f'{kind}<w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" '
            'w:header="851" w:footer="992" w:gutter="0"/><w:cols w:space="425"/><w:docGrid w:type="lines" w:linePitch="312"/></w:sectPr>')


PAGE_BREAK = '<w:r><w:br w:type="page"/></w:r>'
LONG_NOTE = ("这是一条很长的脚注，用来验证脚注在本页放不下时会续排到下一页。" + _fill(380)
             + "\n\n续排部分的第二段：下一页顶部的脚注区应以贯穿版心的续接分隔线开始，而不是普通的短分隔线。" + _fill(300)
             + "\n\n长脚注到此结束。")

PROBES = {
    "C11-01": para("本探针跨 2 页。本节脚注编号为带圈数字，并且每页重新从①开始。")
    + para(run("第一页的第一处引用") + fn("第一页脚注一，编号应为①。") + run("，第二处引用") + fn("第一页脚注二，编号应为②。")
           + run("，第三处引用") + fn("第一页脚注三，编号应为③。") + run("。" + _fill(200)))
    + para(_fill(300) + "下面强制分页。") + para(PAGE_BREAK)
    + para(run("第二页的引用") + fn("第二页脚注一，编号应重新从①开始。") + run("与另一处引用")
           + fn("第二页脚注二，编号应为②。") + run("。" + _fill(120)), sect("decimalEnclosedCircleChinese", "eachPage", False)),
    "C11-02": para("本探针跨 2 页。本节脚注用阿拉伯数字且每节重新编号，下面的长脚注在第一页放不下，应续排到第二页。")
    + para(_fill(1350))
    + para(run("长脚注的引用位于本段") + fn(LONG_NOTE) + run("，其后强制分页。"))
    + para(PAGE_BREAK)
    + para(run("第二页正文。页面底部应先出现续接分隔线，再接上一页未排完的脚注内容，最后是本页自己的脚注")
           + fn("第二页自己的脚注，编号为 2，排在续排内容之后。") + run("。" + _fill(100)), sect("decimal", "eachSect", True)),
    "C11-03": para("文档设置中尾注位于“节的结尾”。本节两处尾注应紧随本节最后一段正文出现，而不是出现在全文末尾。")
    + para(run("第一处尾注引用") + en("本节尾注一，编号为小写罗马数字 i。") + run("，第二处尾注引用")
           + en("本节尾注二，编号为 ii。") + run("。" + _fill(200)))
    + para("本节到此结束，紧接着应看到上面两条尾注。下一个探针所在的节是全文最后一节，其尾注同时位于文档末尾。",
           sect("decimal", "eachSect", True)),
    "C11-04": para("本探针跨 2 页。本页有四条脚注：前三条较短，第四条较长并续排到下一页。第一页脚注区上方是约 5 厘米的短分隔线；"
                   "下一页脚注区上方是贯穿版心的续接分隔线；续排处还有续接通知“（转下页）”。")
    + para(run("短脚注一") + fn("分隔线以上为正文，以下为脚注。") + run("，短脚注二") + fn("分隔线长度约为版心宽度的三分之一。")
           + run("，短脚注三") + fn("续接分隔线与版心同宽。") + run("。" + _fill(1100)))
    + para(run("较长脚注的引用") + fn("这条脚注较长，在本页放不下时续排到下一页。" + _fill(420)
                                 + "\n\n续排段落：位于下一页脚注区，上方是续接分隔线。" + _fill(160)) + run("，其后强制分页。"))
    + para(PAGE_BREAK)
    + para(run("第二页正文。本节还有一条尾注") + en("全文最后一节的尾注，位于文档末尾，编号为 iii。")
           + run("，它出现在全文末尾。")),
}

SECT = sect("decimal", "eachSect", True)

NOTICE_RPR = '<w:sz w:val="18"/><w:szCs w:val="18"/>'
SEPARATORS = {
    "separator": "<w:separator/>",
    "continuationSeparator": "<w:continuationSeparator/>",
}


def _notes_part(kind: str, bodies: list[str], notice: bool) -> bytes:
    """Return footnotes.xml or endnotes.xml with the separator notes first.

    @param kind footnote or endnote.
    @param bodies User notes.
    @param notice Whether to add a continuation notice with id 1.
    @returns Part bytes.
    """
    sep_ppr = '<w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
    out = "".join(f'<w:{kind} w:type="{t}" w:id="{i}"><w:p>{sep_ppr}<w:r>{mark}</w:r></w:p></w:{kind}>'
                  for i, (t, mark) in zip((-1, 0), SEPARATORS.items()))
    if notice:
        out += (f'<w:{kind} w:type="continuationNotice" w:id="1"><w:p><w:pPr><w:spacing w:after="0"/><w:jc w:val="right"/></w:pPr>'
                f'{run("（转下页）", NOTICE_RPR)}</w:p></w:{kind}>')
    root = f"{kind}s"
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:{root} {W_NS}>{out}{"".join(bodies)}</w:{root}>').encode()


STYLES = (
    '<w:style w:type="paragraph" w:styleId="FootnoteText"><w:name w:val="footnote text"/><w:basedOn w:val="Normal"/>'
    '<w:uiPriority w:val="99"/><w:unhideWhenUsed/><w:pPr><w:snapToGrid w:val="0"/><w:jc w:val="left"/></w:pPr>'
    '<w:rPr><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr></w:style>'
    '<w:style w:type="character" w:styleId="FootnoteReference"><w:name w:val="footnote reference"/>'
    '<w:basedOn w:val="DefaultParagraphFont"/><w:uiPriority w:val="99"/><w:unhideWhenUsed/><w:rPr><w:vertAlign w:val="superscript"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="EndnoteText"><w:name w:val="endnote text"/><w:basedOn w:val="Normal"/>'
    '<w:uiPriority w:val="99"/><w:unhideWhenUsed/><w:pPr><w:snapToGrid w:val="0"/><w:jc w:val="left"/></w:pPr></w:style>'
    '<w:style w:type="character" w:styleId="EndnoteReference"><w:name w:val="endnote reference"/>'
    '<w:basedOn w:val="DefaultParagraphFont"/><w:uiPriority w:val="99"/><w:unhideWhenUsed/><w:rPr><w:vertAlign w:val="superscript"/></w:rPr></w:style>'
)

SETTINGS = BASE_SETTINGS.replace(
    "<w:compat>",
    '<w:footnotePr><w:footnote w:id="-1"/><w:footnote w:id="0"/><w:footnote w:id="1"/></w:footnotePr>'
    '<w:endnotePr><w:pos w:val="sectEnd"/><w:numFmt w:val="lowerRoman"/><w:endnote w:id="-1"/><w:endnote w:id="0"/></w:endnotePr>'
    "<w:compat>")

PARTS = {"word/footnotes.xml": _notes_part("footnote", FOOTNOTES, True),
         "word/endnotes.xml": _notes_part("endnote", ENDNOTES, False)}
RELS = ('<Relationship Id="rIdFootnotes" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes" '
        'Target="footnotes.xml"/>'
        '<Relationship Id="rIdEndnotes" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/endnotes" '
        'Target="endnotes.xml"/>')
CONTENT_TYPES = [
    ("/word/footnotes.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml"),
    ("/word/endnotes.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.endnotes+xml"),
]
