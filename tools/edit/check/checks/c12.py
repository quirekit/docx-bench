"""C12 审阅."""
from collections import Counter

from ..docx import q, rpr, runs, text
from ..registry import Result, check
from ._c08_15 import comments, plain_text, revisions, tracked, tracked_text

_ORIG_ITEMS = {
    "ins": ["周四", "请各部门提前十分钟到场", "这是整段插入的新段落"],
    "del": ["周二", "两天", "这是整段删除的段落"],
}


@check("C12-01")
def accept_insert_reject_delete(orig, out):
    """至少一处插入修订被接受（文字变为正文），且至少一处删除修订被拒绝（被删文字恢复为正文）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    els = out.probe("C12-01")
    plain = "".join(plain_text(els).split())
    t_ins, t_del = "".join(tracked_text(els, "w:ins").split()), "".join(tracked_text(els, "w:del").split())
    acc = [s for s in _ORIG_ITEMS["ins"] if s in plain and s not in t_ins]
    rej = [s for s in _ORIG_ITEMS["del"] if s in plain and s not in t_del]
    still = len(tracked(els, "w:ins")) + len(tracked(els, "w:del"))
    note = f"已接受的插入 {acc or '无'}，已拒绝（恢复）的删除 {rej or '无'}；剩余修订 {still} 处"
    if acc and rej and still:
        return Result("保留", note)
    if acc and rej:
        return Result("部分", note + "；导出里再没有任何修订标记，其余修订被一并接受或丢失")
    return Result("部分" if acc or rej else "未体现", note)


@check("C12-02")
def accept_format_revision(orig, out):
    """“这几个字改为加粗”一类字符格式修订至少一处被接受：修订标记消失且新格式（加粗/斜体红色）保留.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    els = out.probe("C12-02")
    remaining = sum(1 for e in revisions(els) if e.tag == q("w:rPrChange"))
    status = {}
    for key, ok in (("这几个字改为加粗", lambda r: rpr(r, "w:b") is not None), ("这几个字改为红色斜体", lambda r: rpr(r, "w:i") is not None)):
        rs = [r for r in runs(els[2] if len(els) > 2 else els[-1]) if key in text(r)] or [r for el in els for r in runs(el, key)]
        if not rs:
            status[key] = "找不到"
        elif any(r.find(f"{q('w:rPr')}/{q('w:rPrChange')}") is not None for r in rs):
            status[key] = "仍是修订"
        elif all(ok(r) for r in rs):
            status[key] = "已接受"
        else:
            status[key] = "格式被还原（拒绝）"
    acc = [k for k, v in status.items() if v == "已接受"]
    note = f"字符格式修订剩余 {remaining} 处；{status}"
    if acc and remaining:
        return Result("保留", note)
    if acc:
        return Result("部分", note + "；其余字符格式修订也已消失（被一并接受或导出丢失）")
    if "格式被还原（拒绝）" in status.values():
        return Result("部分", note + "；修订消失但格式被还原，是拒绝而非接受")
    return Result("未体现", note)


@check("C12-05")
def comment_reply_resolved(orig, out):
    """新增一条挂在已有批注下的回复（commentsExtended 的 paraIdParent），并且某条原本未解决的批注线程标为已解决（done）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    ca, cb = comments(orig), comments(out)
    keys_a = {c["key"] for c in ca}
    done_a = {c["key"] for c in ca if c["done"]}
    replies = [c for c in cb if c["key"] not in keys_a and c["parent"] in keys_a]
    new_other = [c for c in cb if c["key"] not in keys_a and c["parent"] not in keys_a]
    resolved = [c["key"] for c in cb if c["key"] in keys_a and c["done"] and c["key"] not in done_a]
    note = f"新增回复 {len(replies)} 条{'（另有 ' + str(len(new_other)) + ' 条新批注未挂在线程下）' if new_other else ''}；新标为已解决的批注 {len(resolved)} 条"
    if replies and resolved:
        return Result("保留", note)
    if replies or resolved or new_other:
        return Result("部分", note)
    return Result("未体现", note)


@check("C12-06")
def accept_one_author(orig, out):
    """只接受某一位作者的修订：该作者的修订全部消失且文字结果为接受，其他作者的修订数量不变.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    def by_author(d):
        return Counter(e.get(q("w:author")) for e in revisions(d.probe("C12-06")))
    a, b = by_author(orig), by_author(out)
    gone = [x for x in a if b.get(x, 0) == 0]
    cut = [x for x in a if 0 < b.get(x, 0) < a[x]]
    kept = [x for x in a if b.get(x, 0) == a[x]]
    els = out.probe("C12-06")
    plain = "".join(plain_text(els).split())
    wrong = []
    for e in revisions(orig.probe("C12-06")):
        if e.get(q("w:author")) in gone and e.tag in (q("w:ins"), q("w:del")):
            s = "".join(("".join(n.text or "" for n in e.iter(q("w:t"), q("w:delText")))).split())
            if s and ((e.tag == q("w:ins")) != (s in plain)):
                wrong.append(e.get(q("w:author")))
    note = f"修订作者 {dict(a)} → {dict(b)}；已清空 {gone or '无'}，部分减少 {cut or '无'}，未动 {kept or '无'}"
    if len(gone) == 1 and not cut and not wrong:
        return Result("保留", note)
    if wrong:
        return Result("部分", note + "；文字结果与接受不符（像是拒绝）")
    if gone or cut:
        return Result("部分", note + ("；清空了不止一位作者的修订（像是全部接受）" if len(gone) > 1 else ""))
    return Result("未体现", note)
