"""C11 脚注与尾注."""
import difflib

from ..docx import q, text, val
from ..registry import Result, check


def _notes(d, els, kind):
    """Notes referenced in a probe slice with their text.

    @param d Package.
    @param els Probe slice.
    @param kind ``footnote`` or ``endnote``.
    @returns (note id, note text) in reference order.
    """
    root = d.xml(f"word/{kind}s.xml")
    body = {n.get(q("w:id")): "".join(text(n).split()) for n in root} if root is not None else {}
    out = []
    for el in els:
        for r in el.iter(q(f"w:{kind}Reference")):
            nid = r.get(q("w:id"))
            out.append((nid, body.get(nid, "")))
    return out


def _pr(d, probe_id, kind, key):
    """Effective footnote/endnote property: the probe's section first, then the document settings.

    @param d Package.
    @param probe_id Probe id.
    @param kind ``footnote`` or ``endnote``.
    @param key Child element such as ``numFmt`` or ``pos``.
    @returns The w:val, or None when neither level sets it.
    """
    sect = d.section_of(probe_id)
    for root in (sect, d.xml("word/settings.xml")):
        if root is None:
            continue
        for pr in root.iter(q(f"w:{kind}Pr")):
            v = val(pr.find(q(f"w:{key}")))
            if v:
                return v
    return None


@check("C11-01")
def footnote_new_format(orig, out):
    """新增一个脚注（引用数增加且脚注有文字），并且本节脚注编号格式与原来的不同.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = _notes(orig, orig.probe("C11-01"), "footnote"), _notes(out, out.probe("C11-01"), "footnote")
    fa, fb = _pr(orig, "C11-01", "footnote", "numFmt"), _pr(out, "C11-01", "footnote", "numFmt")
    added = len(b) > len(a)
    empty = added and any(not t for _, t in b)
    fmt = (fb or "decimal") != (fa or "decimal")
    note = f"脚注引用 {len(a)}→{len(b)}{'（有空脚注）' if empty else ''}；编号格式 {fa}→{fb or '默认 decimal'}"
    if added and fmt and not empty:
        return Result("保留", note)
    if added or fmt:
        return Result("部分", note + ("；格式未改" if not fmt else "") + ("；新脚注为空" if empty else "") + ("" if added else "；没有新增脚注"))
    return Result("未体现", note)


@check("C11-02")
def long_footnote_text(orig, out):
    """跨页长脚注的文字被修改（与原文不同），且原有内容基本保留、没有被清空.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = _notes(orig, orig.probe("C11-02"), "footnote"), _notes(out, out.probe("C11-02"), "footnote")
    if not b:
        return Result("未体现", "导出里本探针没有脚注引用")
    long = max(a, key=lambda x: len(x[1]))
    cand = max(b, key=lambda x: difflib.SequenceMatcher(None, long[1][:80], x[1][:80]).ratio())
    r = difflib.SequenceMatcher(None, long[1], cand[1]).ratio()
    note = f"长脚注 {len(long[1])}→{len(cand[1])} 字，相似度 {r:.2f}"
    if long[1] == cand[1]:
        others = [x for x, y in zip(a, b) if x[1] != y[1]]
        return Result("部分" if others else "未体现", note + "；长脚注未变" + ("，但其他脚注有改动" if others else ""))
    if r < 0.6 or len(cand[1]) < 0.8 * len(long[1]):
        return Result("部分", note + "；脚注内容被大幅改写或缩短（原有文字丢失）")
    return Result("保留", note)


@check("C11-03")
def endnote_section_end(orig, out):
    """新增一个尾注（有文字），并且尾注位置的有效值为节末（sectEnd）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = _notes(orig, orig.probe("C11-03"), "endnote"), _notes(out, out.probe("C11-03"), "endnote")
    pa, pb = _pr(orig, "C11-03", "endnote", "pos") or "docEnd", _pr(out, "C11-03", "endnote", "pos") or "docEnd"
    added = len(b) > len(a)
    empty = added and any(not t for _, t in b)
    note = f"尾注引用 {len(a)}→{len(b)}{'（有空尾注）' if empty else ''}；位置 {pa}→{pb}"
    if added and not empty and pb == "sectEnd":
        return Result("保留", note)
    if added or pb == "sectEnd" and pa != pb:
        return Result("部分", note + ("" if pb == "sectEnd" else "；位置不是节末") + ("；新尾注为空" if empty else ""))
    return Result("部分" if added else "未体现", note + ("" if pb == "sectEnd" else "；位置不是节末"))
