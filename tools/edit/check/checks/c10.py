"""C10 域与引用."""
import re

from ..docx import paragraphs, q, text, val
from ..registry import Result, check
from ._c08_15 import bookmark_paragraphs, headings, slice_fields, style_name


def _toc_paragraphs(d, els):
    """Paragraphs that are table-of-contents entries.

    @param d Package.
    @param els Probe slice.
    @returns TOC entry paragraphs.
    """
    return [p for p in paragraphs(els) if (style_name(d, p).startswith("toc") or (val(p.find(f"{q('w:pPr')}/{q('w:pStyle')}")) or "").upper().startswith("TOC"))
            and "heading" not in style_name(d, p) and text(p).strip() and "目录" != text(p).strip()]


@check("C10-01")
def toc_new_heading(orig, out):
    """全文新增标题（标题段落数增加，按整篇文档统计），且目录中出现新增标题的条目.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    ha, hb = headings(orig, [orig.body]), headings(out, [out.body])
    toc = " ".join(text(p) for p in _toc_paragraphs(out, out.probe("C10-01")))
    new = [h for h in hb if h and h not in ha]
    if not new:
        return Result("未体现", f"标题未变化（{len(ha)}→{len(hb)} 个）")
    in_toc = [h for h in new if h in toc]
    note = f"全文标题 {len(ha)}→{len(hb)} 个，新标题 {new}；目录中出现 {in_toc or '无'}"
    if len(hb) <= len(ha):
        return Result("部分", note + "；标题数没有增加（只改了标题文字）" + ("，目录已同步" if in_toc else ""))
    if len(in_toc) >= len(hb) - len(ha):
        return Result("保留", note)
    return Result("部分", note + "；目录没有新增条目")


_CAP = re.compile(r"^\s*(图|表|Figure|Table|Fig\.?)\s*(.*)")
_NUM = re.compile(r"\d+(?:[-–.]\d+)*")


def _captions(d, els):
    """Caption paragraphs: those with a SEQ field or text starting with a caption label.

    @param d Package.
    @param els Probe slice.
    @returns (label, minor number or None, text) per caption.
    """
    seq = {id(f["par"]) for f in slice_fields(els) if f["instr"].upper().startswith("SEQ") or "SEQ " in f["instr"].upper()}
    out = []
    for p in paragraphs(els):
        t = text(p).strip()
        m = _CAP.match(t)
        if m and (id(p) in seq or len(t) < 60):
            tok = _NUM.search(m.group(2)[:50])
            out.append((m.group(1), int(re.split(r"[-–.]", tok.group(0))[-1]) if tok else None, t))
    return out


@check("C10-02")
def caption_renumber(orig, out):
    """插入一个与原有题注同标签的新题注，且该标签的题注序号连续（后续编号顺延）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = _captions(orig, orig.probe("C10-02")), _captions(out, out.probe("C10-02"))
    labels = {x[0] for x in a}
    grown = [l for l in labels if sum(x[0] == l for x in b) > sum(x[0] == l for x in a)]
    if not grown:
        if len(b) > len(a):
            return Result("部分", f"新增了题注但标签与原文不同（{[x[2][:12] for x in b if x[0] not in labels]}），没有接上原编号")
        return Result("未体现", f"题注数 {len(a)}→{len(b)}，没有新题注")
    label = grown[0]
    nums = [x[1] for x in b if x[0] == label]
    ok = None not in nums and nums == list(range(nums[0], nums[0] + len(nums)))
    broken = [x[2][:20] for x in b if "Error" in x[2]]
    note = f"“{label}”题注 {sum(x[0] == label for x in a)}→{len(nums)} 个，序号 {nums}"
    if broken:
        return Result("部分", note + f"；题注显示错误文字 {broken[0]}")
    return Result("保留" if ok else "部分", note + ("" if ok else "；序号不连续或重复，后续编号未顺延"))


_REFS = ("REF ", "PAGEREF ", "NOTEREF ")


@check("C10-03")
def cross_reference(orig, out):
    """新增一个 REF/PAGEREF 交叉引用域，且至少一个指向被改动标题的文字型引用，其结果已随标题更新（原有引用未更新只在说明里记录）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    fa = [f for f in slice_fields(orig.probe("C10-03")) if f["instr"].upper().startswith(_REFS)]
    fb = [f for f in slice_fields(out.probe("C10-03")) if f["instr"].upper().startswith(_REFS)]
    ba, bb = bookmark_paragraphs(orig), bookmark_paragraphs(out)
    changed = {n for n, t in bb.items() if n in ba and ba[n] != t}
    stale, fresh = [], []
    for f in fb:
        parts = f["instr"].split()
        name = parts[1] if len(parts) > 1 else ""
        if name in changed and parts[0].upper() == "REF" and not re.search(r"\\[rnwp]\b", f["instr"]):
            (fresh if f["result"].strip() and f["result"].strip() in bb[name] else stale).append(name)
    inserted = len(fb) > len(fa)
    note = f"引用域 {len(fa)}→{len(fb)} 个；标题被改的书签 {len(changed)} 个，其文字型引用已更新 {len(fresh)} 个、仍是旧结果 {len(stale)} 个"
    if inserted and fresh:
        return Result("保留", note + ("（原有引用仍是旧结果，未批量更新域）" if stale else ""))
    if inserted and not changed:
        return Result("部分", note + "；导出里没有看到被引标题被改")
    if inserted or fresh:
        return Result("部分", note + ("" if inserted else "；没有新增引用") + ("；有引用未随标题更新" if stale else ""))
    return Result("未体现", note)


def _links(d, els):
    """External targets and internal anchors of the hyperlinks in a slice.

    @param d Package.
    @param els Probe slice.
    @returns (set of external URLs without trailing slash, set of internal anchor names).
    """
    rel = d.rels()
    ext, anchors = set(), set()
    for el in els:
        for h in el.iter(q("w:hyperlink")):
            if h.get(q("w:anchor")):
                anchors.add(h.get(q("w:anchor")))
            t = rel.get(h.get(q("r:id")))
            if t:
                ext.add(_target(d, h.get(q("r:id"))).rstrip("/"))
    for f in slice_fields(els):
        m = re.match(r'HYPERLINK\s+(?:\\l\s+)?"([^"]+)"(.*)', f["instr"], re.I)
        if m:
            if "\\l" in f["instr"].lower():
                anchors.add(m.group(1))
            else:
                ext.add(m.group(1).rstrip("/"))
        elif f["instr"].upper().startswith("REF "):
            anchors.add(f["instr"].split()[1])
    return ext, anchors


def _target(d, rid):
    """External target text of a relationship id in the main document.

    @param d Package.
    @param rid Relationship id.
    @returns The Target attribute.
    """
    root = d.xml("word/_rels/document.xml.rels")
    return next((r.get("Target") for r in root if r.get("Id") == rid), "")


@check("C10-04")
def hyperlink_bookmark(orig, out):
    """某个外部超链接地址改变，并新增了一个书签且有链接指向该书签.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    ea, aa = _links(orig, orig.probe("C10-04"))
    eb, ab = _links(out, out.probe("C10-04"))
    bm_a, bm_b = set(bookmark_paragraphs(orig)), set(bookmark_paragraphs(out))
    new_bm = {n for n in bm_b - bm_a if not n.startswith("_")}
    changed = eb - ea
    linked = sorted(new_bm & ab)
    note = f"新外部地址 {sorted(changed) or '无'}；新书签 {sorted(new_bm) or '无'}，其中被链接的 {linked or '无'}"
    if changed and linked:
        return Result("保留", note)
    if changed or new_bm:
        return Result("部分", note)
    return Result("未体现", note)
