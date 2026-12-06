"""C12 审阅：修订、批注、回复、已解决与多作者，批注线程写入 comments / commentsExtended / commentsIds。"""
from itertools import count
from xml.sax.saxutils import escape

from helpers import cell, table
from ooxml import para, run

AUTHORS = {"甲": ("审阅者甲", "2026-03-02T09:15:00Z"), "乙": ("审阅者乙", "2026-03-03T14:40:00Z"),
           "丙": ("审阅者丙", "2026-03-05T10:05:00Z"), "丁": ("审阅者丁", "2026-03-06T16:30:00Z")}
_ids = count(100)


def _rev(who: str) -> str:
    """Return the shared revision attributes for one author.

    @param who Author key in AUTHORS.
    @returns Attribute string with a fresh w:id.
    """
    author, date = AUTHORS[who]
    return f'w:id="{next(_ids)}" w:author="{author}" w:date="{date}"'


def ins(text: str, who: str = "甲", rpr: str = "") -> str:
    """Return inserted text.

    @param text Inserted text.
    @param who Author key.
    @param rpr Run properties.
    @returns w:ins XML.
    """
    return f"<w:ins {_rev(who)}>{run(text, rpr)}</w:ins>"


def dele(text: str, who: str = "甲", rpr: str = "") -> str:
    """Return deleted text.

    @param text Deleted text.
    @param who Author key.
    @param rpr Run properties.
    @returns w:del XML.
    """
    props = f"<w:rPr>{rpr}</w:rPr>" if rpr else ""
    return f'<w:del {_rev(who)}><w:r>{props}<w:delText xml:space="preserve">{escape(text)}</w:delText></w:r></w:del>'


def mark(kind: str, who: str = "甲") -> str:
    """Return paragraph-mark run properties recording an inserted or deleted paragraph mark.

    @param kind ins, del, moveFrom or moveTo.
    @param who Author key.
    @returns w:rPr XML for w:pPr.
    """
    return f"<w:rPr><w:{kind} {_rev(who)}/></w:rPr>"


def fmt_change(text: str, new_rpr: str, old_rpr: str, who: str) -> str:
    """Return a run whose formatting change is tracked.

    @param text Run text.
    @param new_rpr Current run properties.
    @param old_rpr Run properties before the change.
    @param who Author key.
    @returns w:r XML.
    """
    return run(text, f"{new_rpr}<w:rPrChange {_rev(who)}><w:rPr>{old_rpr}</w:rPr></w:rPrChange>")


def _moved(kind: str) -> str:
    """Return the moved paragraph at its source or destination.

    @param kind moveFrom or moveTo.
    @returns w:p XML with the named move range.
    """
    author, date = AUTHORS["丙"]
    range_id = next(_ids)
    body = (f'<w:{kind}RangeStart w:id="{range_id}" w:author="{author}" w:date="{date}" w:name="move3"/>'
            f'<w:{kind} {_rev("丙")}>{run("丙段：这是被移动的段落。")}</w:{kind}>'
            f'<w:{kind}RangeEnd w:id="{range_id}"/>')
    return para(body, mark(kind, "丙"))


COMMENTS = [
    # (id, author key, text, parent id, done)
    (0, "甲", "这里的数据来源需要补充说明。", None, False),
    (1, "乙", "已在附录中补充，请确认。", 0, False),
    (2, "乙", "建议把“季度”改为“年度”。", None, True),
    (3, "甲", "已修改，此条可以关闭。", 2, True),
    (4, "丙", "丙的批注：术语前后要统一。", None, False),
    (5, "丁", "丁的批注：同意丙的意见。", 4, False),
]


def _para_id(cid: int) -> str:
    """Return the w14:paraId of a comment's paragraph.

    @param cid Comment id.
    @returns Eight hex digits.
    """
    return f"1A2B{cid:04X}"


def anchor(ids: list[int], text: str) -> str:
    """Return commented text whose range is shared by a thread.

    @param ids Comment ids anchored on the same text, parent first.
    @param text Commented text.
    @returns Run-level XML with ranges and references.
    """
    out = "".join(f'<w:commentRangeStart w:id="{i}"/>' for i in ids) + run(text)
    for i in ids:
        out += (f'<w:commentRangeEnd w:id="{i}"/><w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr>'
                f'<w:commentReference w:id="{i}"/></w:r>')
    return out


def _comments_xml() -> str:
    """Return word/comments.xml.

    @returns Part XML.
    """
    items = []
    for cid, who, text, _, _ in COMMENTS:
        author, date = AUTHORS[who]
        items.append(
            f'<w:comment w:id="{cid}" w:author="{author}" w:date="{date}" w:initials="{who}">'
            f'<w:p w14:paraId="{_para_id(cid)}" w14:textId="77777777"><w:pPr><w:pStyle w:val="CommentText"/></w:pPr>'
            f'<w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr><w:annotationRef/></w:r>{run(text)}</w:p></w:comment>')
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:comments xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
            'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" '
            'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" mc:Ignorable="w14">'
            + "".join(items) + "</w:comments>")


def _comments_extended_xml() -> str:
    """Return word/commentsExtended.xml with reply parents and resolved state.

    @returns Part XML.
    """
    items = []
    for cid, _, _, parent, done in COMMENTS:
        parent_attr = f' w15:paraIdParent="{_para_id(parent)}"' if parent is not None else ""
        items.append(f'<w15:commentEx w15:paraId="{_para_id(cid)}"{parent_attr} w15:done="{1 if done else 0}"/>')
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w15:commentsEx xmlns:w15="http://schemas.microsoft.com/office/word/2012/wordml" '
            'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" mc:Ignorable="w15">'
            + "".join(items) + "</w15:commentsEx>")


def _comments_ids_xml() -> str:
    """Return word/commentsIds.xml with durable ids.

    @returns Part XML.
    """
    items = "".join(f'<w16cid:commentId w16cid:paraId="{_para_id(cid)}" w16cid:durableId="{0x3C000000 + cid:08X}"/>'
                    for cid, *_ in COMMENTS)
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w16cid:commentsIds xmlns:w16cid="http://schemas.microsoft.com/office/word/2016/wordml/cid" '
            'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" mc:Ignorable="w16cid">'
            + items + "</w16cid:commentsIds>")


def _people_xml() -> str:
    """Return word/people.xml listing comment authors.

    @returns Part XML.
    """
    people = "".join(f'<w15:person w15:author="{name}"><w15:presenceInfo w15:providerId="None" w15:userId="{name}"/></w15:person>'
                     for name, _ in AUTHORS.values())
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w15:people xmlns:w15="http://schemas.microsoft.com/office/word/2012/wordml" '
            'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" mc:Ignorable="w15">'
            + people + "</w15:people>")


def _row(texts: list[str], kind: str | None = None, who: str = "甲") -> str:
    """Return a table row, optionally tracked as inserted or deleted.

    @param texts Cell texts.
    @param kind None, ins or del.
    @param who Author key.
    @returns w:tr XML.
    """
    trpr = f"<w:trPr><w:{kind} {_rev(who)}/></w:trPr>" if kind else ""
    cells = ""
    for t in texts:
        if kind == "ins":
            cells += cell(para(ins(t, who), mark("ins", who)), 3000)
        elif kind == "del":
            cells += cell(para(dele(t, who), mark("del", who)), 3000)
        else:
            cells += cell(t, 3000)
    return f"<w:tr>{trpr}{cells}</w:tr>"


SAMPLE_P = '<w:spacing w:after="160"/>'

PROBES = {
    "C12-01": "".join([
        para(run("本段包含插入与删除修订：会议定于") + dele("周二", "甲") + ins("周四", "甲")
             + run("上午召开，") + ins("请各部门提前十分钟到场，", "甲") + run("会期") + dele("两天", "甲") + run("一天。"), SAMPLE_P),
        para(ins("这是整段插入的新段落，段落标记也是插入修订。", "甲"), SAMPLE_P + mark("ins", "甲")),
        para(dele("这是整段删除的段落，接受修订后与下一段不会合并成空行。", "甲"), SAMPLE_P + mark("del", "甲")),
        para(run("删除段之后的普通段落。"), SAMPLE_P),
    ]),
    "C12-02": "".join([
        para(run("字符格式修订：") + fmt_change("这几个字改为加粗", "<w:b/><w:bCs/>", "", "乙")
             + run("，") + fmt_change("这几个字改为红色斜体", '<w:i/><w:color w:val="FF0000"/>', "", "乙")
             + run("，") + fmt_change("这几个字取消了下划线", "", '<w:u w:val="single"/>', "乙") + run("。"), SAMPLE_P),
        para(run("段落格式修订：本段由两端对齐改为居中，并增加了首行缩进两字符。"),
             '<w:spacing w:after="160"/><w:ind w:firstLineChars="200" w:firstLine="420"/><w:jc w:val="center"/>'
             f'<w:pPrChange {_rev("乙")}><w:pPr><w:spacing w:after="160"/><w:jc w:val="both"/></w:pPr></w:pPrChange>'),
    ]),
    "C12-03": "".join([
        para(run("原第三段被移动到第一段之前；接受修订后顺序为：丙、甲、乙。"), SAMPLE_P),
        _moved("moveTo"),
        para(run("甲段：这是原来的第一段。")),
        para(run("乙段：这是原来的第二段。")),
        _moved("moveFrom"),
    ]),
    "C12-04": para(run("表格中第二行为插入的行，第三行为删除的行。"), SAMPLE_P) + table([
        _row(["项目", "数量", "备注"]),
        _row(["新增项目", "12", "整行插入"], "ins", "甲"),
        _row(["作废项目", "3", "整行删除"], "del", "乙"),
        _row(["保留项目", "8", "未修订"]),
    ], [3000, 3000, 3000]) + para(""),
    "C12-05": "".join([
        para(run("第一条批注有一条回复：") + anchor([0, 1], "本季度销售额同比增长百分之十二") + run("。"), SAMPLE_P),
        para(run("第二条批注及其回复已标记为已解决：") + anchor([2, 3], "季度目标") + run("按期完成。"), SAMPLE_P),
    ]),
    "C12-06": "".join([
        para(run("四位审阅者在同一段落留下修订与批注，修订颜色应按作者区分：")),
        para(run("项目") + ins("第一阶段", "甲") + run("的") + dele("初步", "乙") + run("方案") + ins("已经", "丙")
             + run("通过评审，") + fmt_change("实施日期另行通知", "<w:b/>", "", "丁") + run("。") + anchor([4, 5], "术语"), SAMPLE_P),
        para(run("作者与时间：审阅者甲 2026-03-02，审阅者乙 2026-03-03，审阅者丙 2026-03-05，审阅者丁 2026-03-06。")),
    ]),
}

STYLES = (
    '<w:style w:type="paragraph" w:styleId="CommentText"><w:name w:val="annotation text"/><w:basedOn w:val="Normal"/>'
    '<w:uiPriority w:val="99"/><w:unhideWhenUsed/><w:pPr><w:jc w:val="left"/></w:pPr></w:style>'
    '<w:style w:type="character" w:styleId="CommentReference"><w:name w:val="annotation reference"/>'
    '<w:basedOn w:val="DefaultParagraphFont"/><w:uiPriority w:val="99"/><w:unhideWhenUsed/><w:rPr><w:sz w:val="21"/></w:rPr></w:style>'
)

PARTS = {
    "word/comments.xml": _comments_xml().encode(),
    "word/commentsExtended.xml": _comments_extended_xml().encode(),
    "word/commentsIds.xml": _comments_ids_xml().encode(),
    "word/people.xml": _people_xml().encode(),
}

RELS = (
    '<Relationship Id="rIdComments" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments" Target="comments.xml"/>'
    '<Relationship Id="rIdCommentsEx" Type="http://schemas.microsoft.com/office/2011/relationships/commentsExtended" Target="commentsExtended.xml"/>'
    '<Relationship Id="rIdCommentsIds" Type="http://schemas.microsoft.com/office/2016/09/relationships/commentsIds" Target="commentsIds.xml"/>'
    '<Relationship Id="rIdPeople" Type="http://schemas.microsoft.com/office/2011/relationships/people" Target="people.xml"/>'
)

CONTENT_TYPES = [
    ("/word/comments.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml"),
    ("/word/commentsExtended.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.commentsExtended+xml"),
    ("/word/commentsIds.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.commentsIds+xml"),
    ("/word/people.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.people+xml"),
]
