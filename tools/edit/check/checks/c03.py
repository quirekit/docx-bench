"""C03 样式."""
import re

from ..docx import Docx, paragraphs, ppr, q, text, val
from ..registry import Result, check
from ._c01_04_lib import (attr, eff_rattr, eff_rpr, find_by_label, norm, pairs, par_style_id, style_chain, text_runs)


def _fonts(doc: Docx, par) -> set:
    """段落文字 run 的生效字体（ascii, eastAsia）集合.

    @param doc 文档包。
    @param par 段落。
    @returns 字体二元组集合。
    """
    return {(eff_rattr(doc, par, r, "w:rFonts", "ascii"), eff_rattr(doc, par, r, "w:rFonts", "eastAsia")) for r in text_runs(par)}


def _own_fonts(doc: Docx, par):
    """段落所用样式自身 rPr 的字体属性（不含继承）.

    @param doc 文档包。
    @param par 段落。
    @returns (ascii, eastAsia)。
    """
    chain = style_chain(doc, par_style_id(doc, par))
    rf = chain[0].find(f"{q('w:rPr')}/{q('w:rFonts')}") if chain else None
    return attr(rf, "ascii"), attr(rf, "eastAsia")


@check("C03-01")
def style_inheritance(orig, out):
    """改了某个样式的字体后，基于它的派生样式段落（标题1→派生标题，或继承层级 1→2→3）的生效字体应随之变为同一字体.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    groups = [["一级标题", "派生标题"], ["继承层级1", "继承层级2", "继承层级3"]]
    show = lambda s: "/".join(sorted(f"{a or '-'}+{e or '-'}" for a, e in s))
    best, notes = None, []
    for names in groups:
        po = [find_by_label(paragraphs(orig.probe("C03-01")), n) for n in names]
        pn = [find_by_label(paragraphs(out.probe("C03-01")), n) for n in names]
        if None in po or None in pn:
            continue
        fo, fn = [_fonts(orig, p) for p in po], [_fonts(out, p) for p in pn]
        changed = [a != b for a, b in zip(fo, fn)]
        if not any(changed):
            continue
        first = changed.index(True)
        own = _own_fonts(out, pn[first]) != _own_fonts(orig, po[first])
        derived = list(range(first + 1, len(names)))
        follows = bool(derived) and all(changed[i] and fn[i] == fn[first] for i in derived)
        where = f"“{names[first]}”的{'样式' if own else '段落直接格式'}字体改为 {show(fn[first])}"
        if follows and own:
            return Result("保留", where + f"，派生的“{names[-1]}”随之变化")
        res = Result("部分", where + ("，但派生样式的字体未随之变化" if not follows else "，改在段落直接格式上而非样式")
                     if derived else where + "，已是最末层，无派生样式可验证")
        best = best or res
    return best or Result("未体现", "标题1/继承层级各组的生效字体都未变")


def _style_sz_after(doc: Docx, par):
    """只按样式链与文档默认（不含直接格式）解析的字号与段后间距.

    @param doc 文档包。
    @param par 段落。
    @returns (sz, after)。
    """
    sz = after = None
    root = doc.xml("word/styles.xml")
    levels = style_chain(doc, par_style_id(doc, par))
    if root is not None:
        dd = root.find(q("w:docDefaults"))
        if dd is not None:
            levels = levels + [dd]
    for s in levels:
        rp = s.find(f"{q('w:rPr')}/{q('w:sz')}") if s.tag == q("w:style") else s.find(f"{q('w:rPrDefault')}/{q('w:rPr')}/{q('w:sz')}")
        sp = s.find(f"{q('w:pPr')}/{q('w:spacing')}") if s.tag == q("w:style") else s.find(f"{q('w:pPrDefault')}/{q('w:pPr')}/{q('w:spacing')}")
        sz = sz or attr(rp, "val")
        after = after or attr(sp, "after")
    return sz, after


@check("C03-02")
def normal_style(orig, out):
    """“正文”样式的字号与段后间距都应与原文不同（样式层面，非段落直接格式）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    po = find_by_label(paragraphs(orig.probe("C03-02")), "无样式段落")
    pn = find_by_label(paragraphs(out.probe("C03-02")), "无样式段落")
    if po is None or pn is None:
        return Result("无法判定", "找不到“无样式段落”示例")
    so, sn = _style_sz_after(orig, po), _style_sz_after(out, pn)
    r = next(iter(text_runs(pn)), None)
    eff_sz = attr(eff_rpr(out, pn, r, "w:sz"), "val") if r is not None else None
    sp = pn.find(f"{q('w:pPr')}/{q('w:spacing')}")
    eff_after = attr(sp, "after") or sn[1]
    note = f"正文样式字号 {so[0]}→{sn[0]}，段后 {so[1] or '无'}→{sn[1] or '无'}；示例段实际字号 {eff_sz}，段后 {eff_after}"
    sz_ok, af_ok = sn[0] != so[0], (sn[1] or "0") != (so[1] or "0")
    if sz_ok and af_ok:
        return Result("保留", note)
    direct = (eff_sz != so[0]) + ((eff_after or "0") != (so[1] or "0"))
    if sz_ok or af_ok or direct:
        return Result("部分", note + ("（只改了一项）" if sz_ok or af_ok else "（改在段落直接格式上，样式本身未改）"))
    return Result("未体现", note)


_KEY = {"color", "sz", "b", "i", "u", "strike", "jc", "ind", "highlight", "shd", "spacing", "vertAlign"}


def _direct(par) -> set:
    """段落及其 run 上的关键直接格式（标签, 值）集合.

    @param par 段落。
    @returns 集合。
    """
    out = set()
    def add(el):
        tag = el.tag.split("}")[1]
        if tag in _KEY:
            attrs = tuple(sorted((k.split("}")[1], v) for k, v in el.attrib.items() if not k.split("}")[1].endswith(("Chars", "themeColor"))))
            if tag in ("b", "i", "u", "strike"):
                attrs = (("val", "0" if val(el) in ("0", "false", "none") else "1"),)
            out.add((tag, attrs))
    for el in par.findall(q("w:pPr")) and par.find(q("w:pPr")):
        add(el)
    for r in par.iter(q("w:r")):
        if text(r).strip():
            for el in r.findall(q("w:rPr")) and r.find(q("w:rPr")):
                add(el)
    return out


@check("C03-05")
def clear_direct(orig, out):
    """应有带直接格式的样式段落被清除直接格式（该段原有的关键直接格式不再保留）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    full, part = [], []
    for o, p in pairs(paragraphs(orig.probe("C03-05"))[2:], paragraphs(out.probe("C03-05"))[2:], 6):
        if p is None:
            continue
        do, dn = _direct(o), _direct(p)
        if not do:
            continue
        kept = do & dn
        if not kept:
            full.append(norm(text(o))[:8])
        elif kept != do:
            part.append(norm(text(o))[:8])
    if full:
        return Result("保留", f"“{full[0]}”的直接格式已清除" + (f"（共 {len(full)} 段）" if len(full) > 1 else ""))
    if part:
        return Result("部分", f"“{part[0]}”只清除了部分直接格式")
    return Result("未体现", "带直接格式的段落都保持原状")
