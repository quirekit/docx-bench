"""C04 列表与编号."""
from ..docx import Docx, paragraphs, text
from ..registry import Result, check
from ._c01_04_lib import find_by_label, norm, num_level, num_of, par_style_id, style_chain
from ..docx import q, val


def _numbered(doc: Docx, probe_id: str) -> list:
    """探针内带编号的段落及其（numId, ilvl）.

    @param doc 文档包。
    @param probe_id 探针 id。
    @returns (段落, numId, ilvl) 列表。
    """
    out = []
    for p in paragraphs(doc.probe(probe_id)):
        n, lvl = num_of(doc, p)
        if n is not None:
            out.append((p, n, lvl))
    return out


@check("C04-01")
def multilevel_insert(orig, out):
    """多级列表中应新增一项，其层级比前一个编号项更深（降级）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    old = {norm(text(p)) for p in paragraphs(orig.probe("C04-01"))}
    items = _numbered(out, "C04-01")
    new = [(i, p, n, l) for i, (p, n, l) in enumerate(items) if norm(text(p)) not in old and norm(text(p))]
    if not new:
        return Result("未体现", "没有新增的编号项")
    i, p, n, lvl = new[0]
    prev_lvl = items[i - 1][2] if i else None
    kept = {n_ for q_, n_, _ in items if norm(text(q_)) in old}
    note = f"新增“{norm(text(p))[:6]}”层级 {lvl}，前一项层级 {prev_lvl}；原有项所在列表 {sorted(kept)}"
    if prev_lvl is None or lvl <= prev_lvl:
        return Result("部分", note + "（新项没有比前一项更深，未降级）")
    return Result("保留", note)


@check("C04-02")
def chinese_numbering(orig, out):
    """一级编号应为“第%1、”式中文数字格式，且起始值不再是 1.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    par = find_by_label(paragraphs(out.probe("C04-02")), "总则")
    if par is None:
        return Result("无法判定", "找不到一级编号项“总则”")
    n, lvl = num_of(out, par)
    if n is None:
        return Result("未体现", "“总则”不再带编号")
    d = num_level(out, n, lvl)
    fmt_ok = "第%1" in (d.get("text") or "") and (d.get("fmt") or "").startswith("chinese")
    start = d.get("startOverride") or d.get("start")
    start_ok = start not in (None, "1")
    note = f"一级编号 {d.get('fmt')} “{d.get('text')}”，起始值 {start}"
    return Result("保留" if fmt_ok and start_ok else "部分" if fmt_ok or start_ok else "未体现", note)


def _heading_level(doc: Docx, par) -> int | None:
    """段落样式（含基样式）是标题几级.

    @param doc 文档包。
    @param par 段落。
    @returns 1 起的标题级别，不是标题则 None。
    """
    import re
    for s in style_chain(doc, par_style_id(doc, par)):
        m = re.fullmatch(r"(?:heading|标题)\s*(\d)", (val(s.find(q("w:name"))) or "").lower())
        if m:
            return int(m.group(1))
    return None


@check("C04-03")
def heading_numbering(orig, out):
    """原正文段落应变为“标题 2”样式，并带上标题编号（生效 numPr）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    par = find_by_label(paragraphs(out.probe("C04-03")), "标题之间的正文段落")
    if par is None:
        return Result("无法判定", "找不到“标题之间的正文段落”")
    lvl = _heading_level(out, par)
    n, il = num_of(out, par)
    d = num_level(out, n, il) if n else {}
    note = f"该段标题级别 {lvl}，编号 {('“' + str(d.get('text')) + '”') if n else '无'}"
    if lvl == 2 and n:
        return Result("保留", note)
    if lvl or n:
        return Result("部分", note + ("（套了标题样式但没有编号）" if lvl and not n else "（有编号但不是标题 2）" if lvl != 2 and not lvl else "（标题级别不是 2）"))
    return Result("未体现", "仍是普通正文，无标题样式和编号")


@check("C04-04")
def restart_numbering(orig, out):
    """“继续编号：应为4”一项应脱离列表 A 并从 1 重新开始，其后一项应在同一新列表里.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    pars = paragraphs(out.probe("C04-04"))
    a, c1, c2 = (find_by_label(pars, k) for k in ("列表A第一项", "继续编号：应为4", "继续编号：应为5"))
    if None in (a, c1, c2):
        return Result("无法判定", "找不到列表 A 或继续编号示例")
    (na, _), (n1, l1), (n2, _) = num_of(out, a), num_of(out, c1), num_of(out, c2)
    if n1 is None:
        return Result("未体现", "“继续编号”项没有编号了")
    if n1 == na:
        return Result("未体现", f"仍与列表 A 同为 numId {na}，会接着编号")
    d = num_level(out, n1, l1)
    start = d.get("startOverride") or d.get("start")
    restart = start == "1" and (d.get("abstract") != num_level(out, na, 0).get("abstract") or "startOverride" in d)
    note = f"该项 numId {n1}（列表 A 为 {na}），起始值 {start}；下一项 numId {n2}"
    if not restart:
        return Result("部分", note + "，起始值不是 1")
    if n2 != n1:
        return Result("部分", note + "（下一项仍挂在原列表，会接续原编号而不是 2）")
    return Result("保留", note)


@check("C04-05")
def legal_numbering(orig, out):
    """第二级编号的“正规形式”（isLgl）应关闭：各“第二级”示例项都不再是正规形式.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    items = [p for p in paragraphs(out.probe("C04-05")) if norm(text(p)).startswith("第二级")]
    if not items:
        return Result("无法判定", "找不到第二级示例项")
    flags = []
    for p in items:
        n, lvl = num_of(out, p)
        flags.append(bool(num_level(out, n, lvl).get("legal")) if n else None)
    legal = sum(f is True for f in flags)
    if None in flags:
        return Result("无法判定", "有第二级示例项不带编号")
    if legal == 0:
        return Result("保留", f"{len(flags)} 个第二级示例项都已不是正规形式（原文为正规形式）")
    if legal < len(flags):
        return Result("部分", f"只有 {len(flags) - legal}/{len(flags)} 个第二级示例项关闭了正规形式")
    return Result("未体现", "第二级仍为正规形式（isLgl）")


@check("C04-06")
def bullet_change(orig, out):
    """应有项目符号层级的符号字符或字体与原文不同（含改为图片项目符号），等价字形不算.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    def sig(doc, p):
        n, lvl = num_of(doc, p)
        d = num_level(doc, n, lvl) if n else {}
        ch = d.get("text") or ""
        font = (d.get("font") or "").lower()
        if ch in ("", "•") and font in ("symbol", ""):
            ch = "sym-dot"
        elif ch in ("●", ""):
            ch = "dot"
        return (d.get("fmt"), ch, d.get("picbullet"), font if ch not in ("sym-dot", "dot") else "")
    diffs = []
    for p in paragraphs(out.probe("C04-06"))[2:]:
        k = norm(text(p))
        o = next((x for x in paragraphs(orig.probe("C04-06")) if norm(text(x)) == k), None)
        if o is None or num_of(out, p)[0] is None:
            continue
        so, sn = sig(orig, o), sig(out, p)
        if so != sn and sn[1]:
            diffs.append((k[:6], so[1:3], sn[1:3]))
    if diffs:
        k, so, sn = diffs[0]
        return Result("保留", f"“{k}”的项目符号由 {so[0]!r} 变为 {sn[0]!r}" + ("（图片符号）" if sn[1] else ""))
    return Result("未体现", "各层项目符号的字符、字体和图片设置都与原文一致")
