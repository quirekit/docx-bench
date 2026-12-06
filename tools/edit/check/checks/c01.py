"""C01 字符格式."""
from ..docx import find_paragraph, rpr, runs, val
from ..registry import Result, check


@check("C01-03")
def underline(orig, out):
    """把单下划线改为波浪线并改下划线颜色：单线那一行的下划线应为 wave 且带非黑颜色.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    par = find_paragraph(out.probe("C01-03"), "单线：")
    if par is None:
        return Result("无法判定", "找不到“单线：”一行")
    us = [rpr(r, "w:u") for r in runs(par) if "单线" not in r.xpath("string()")]
    us = [u for u in us if u is not None]
    if not us:
        return Result("未体现", "单线一行的文字没有下划线")
    kinds = {val(u) for u in us}
    colors = {val(u, "w:color") for u in us} - {None, "auto", "000000"}
    wavy = {"wave", "wavyHeavy", "wavyDouble"}
    if kinds and kinds <= wavy and colors:
        return Result("保留", f"下划线为 {','.join(sorted(kinds))}，颜色 {','.join(sorted(colors))}")
    if kinds & wavy or colors:
        return Result("部分", f"线型 {','.join(sorted(k or '-' for k in kinds))}，颜色 {','.join(sorted(colors)) or '无'}")
    return Result("未体现", f"仍为 {','.join(sorted(k or '-' for k in kinds))}，无颜色")
import re
from collections import Counter

from ..docx import paragraphs, q, text
from ._c01_04_lib import attr, body_runs, chars_with_runs, eff_rattr, eff_rpr, find_by_label, norm, pairs


def _is_hei(name: str | None) -> bool:
    """字体名是否为黑体类（黑体、SimHei、Heiti、冬青黑体等）.

    @param name 字体名。
    @returns 是否黑体类。
    """
    return bool(name) and bool(re.search(r"黑|hei", name, re.I))


@check("C01-01")
def mixed_fonts(orig, out):
    """“宋体 + Times New Roman”一行：汉字应改为黑体类、英文字母应改为 Arial.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    par = find_by_label(paragraphs(out.probe("C01-01")), "宋体+TimesNewRoman")
    if par is None:
        return Result("无法判定", "找不到“宋体 + Times New Roman”一行")
    cjk, lat = [], []
    for ch, run in chars_with_runs(par):
        if "一" <= ch <= "鿿":
            ea = eff_rattr(out, par, run, "w:rFonts", "eastAsia")
            if ea is None and eff_rattr(out, par, run, "w:rFonts", "hint") == "eastAsia":
                ea = eff_rattr(out, par, run, "w:rFonts", "ascii")
            cjk.append(ea)
        elif ch.isascii() and ch.isalpha():
            lat.append(eff_rattr(out, par, run, "w:rFonts", "ascii") or eff_rattr(out, par, run, "w:rFonts", "hAnsi"))
    hei = any(_is_hei(f) for f in cjk)
    arial = any((f or "").lower() == "arial" for f in lat)
    cjk_fonts = sorted({f or "-" for f in cjk})
    notes = f"汉字字体 {'/'.join(cjk_fonts)}，英文字体 {'/'.join(sorted({f or '-' for f in lat}))}"
    if hei and arial:
        return Result("保留", notes)
    if hei or arial or any(f and f != "宋体" and not _is_hei(f) for f in cjk):
        return Result("部分", notes + ("（汉字已改黑体）" if hei else "（英文已改 Arial）" if arial else "（汉字改成了非黑体）"))
    return Result("未体现", notes + "，均未变")


@check("C01-02")
def font_size(orig, out):
    """应有一行（标签+示例文字）的字号为 20 磅（w:sz=40），原文没有 20 磅的行.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    changed, hit = [], []
    pairs_ = pairs(paragraphs(orig.probe("C01-02"))[2:], paragraphs(out.probe("C01-02"))[2:])
    for o, p in pairs_:
        if p is None:
            continue
        def sizes(doc, par):
            return {attr(eff_rpr(doc, par, r, "w:sz"), "val") for r in body_runs(par, "\0")}
        so, sp = sizes(orig, o), sizes(out, p)
        if sp != so:
            changed.append((norm(text(p))[:4], sp))
            if sp == {"40"}:
                hit.append(norm(text(p))[:4])
    if hit:
        return Result("保留", f"“{hit[0]}”行字号为 20 磅（sz=40）")
    if changed:
        return Result("部分", f"改了字号但不是 20 磅：{changed[0][0]} → {sorted(map(str, changed[0][1]))}")
    return Result("未体现", "所有字号行与原文一致")


@check("C01-05")
def super_sub(orig, out):
    """“m2”的上标应变下标，且有原文没有的文字被提升 3 磅（w:position=6）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    def info(doc):
        par = find_by_label(paragraphs(doc.probe("C01-05")), "水分子")
        sup = sum(1 for r in runs(par) if val(rpr(r, "w:vertAlign")) == "superscript")
        sub = sum(1 for r in runs(par) if val(rpr(r, "w:vertAlign")) == "subscript")
        raised = {text(r) for r in runs(par) if attr(rpr(r, "w:position"), "val") == "6"}
        return sup, sub, raised
    if find_by_label(paragraphs(out.probe("C01-05")), "水分子") is None:
        return Result("无法判定", "找不到“水分子”一行")
    (osup, osub, orais), (sup, sub, rais) = info(orig), info(out)
    sub_ok = sup < osup and sub > osub
    wrong_sub = not sub_ok and sub > osub
    new_raise = sorted(rais - orais)
    pos_ok = bool(new_raise)
    note = f"上标 {osup}→{sup}、下标 {osub}→{sub}；新增提升 3 磅的文字：{'、'.join(new_raise) or '无'}"
    if sub_ok and pos_ok:
        return Result("保留", note)
    if sub_ok or pos_ok or wrong_sub:
        return Result("部分", note + ("（下标加在了别处，上标仍在）" if wrong_sub else ""))
    return Result("未体现", note)


@check("C01-06")
def spacing_scale(orig, out):
    """“加宽 3 磅”行的间距应为紧缩 1 磅（w:spacing=-20），“缩放 200%”行应为 150%（w:w=150）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    pars = paragraphs(out.probe("C01-06"))
    a, b = find_by_label(pars, "加宽3磅"), find_by_label(pars, "缩放200%")
    if a is None or b is None:
        return Result("无法判定", "找不到加宽或缩放行")
    sp = {eff_rattr(out, a, r, "w:spacing", "val") for r in body_runs(a)}
    sc = {eff_rattr(out, b, r, "w:w", "val") for r in body_runs(b)}
    ok1, ok2 = sp == {"-20"}, sc == {"150"}
    note = f"加宽行间距 {sorted(map(str, sp))}（要 -20），缩放行 {sorted(map(str, sc))}（要 150）"
    return Result("保留" if ok1 and ok2 else "部分" if ok1 or ok2 else "未体现", note)


def _shd_visible(run) -> bool:
    """run 是否带可见底纹（非 auto/白色纯底、非 nil）.

    @param run 运行。
    @returns 是否有底纹。
    """
    shd = rpr(run, "w:shd")
    if shd is None or val(shd) == "nil":
        return False
    fill = (attr(shd, "fill") or "auto").upper()
    return fill not in ("AUTO", "FFFFFF") or val(shd) not in ("clear", None)


def _greenish(hex_: str | None) -> bool:
    """十六进制颜色是否偏绿（G 分量最大且明显）.

    @param hex_ 6 位十六进制。
    @returns 是否偏绿。
    """
    if not hex_ or not re.fullmatch(r"[0-9A-Fa-f]{6}", hex_):
        return False
    r, g, b = (int(hex_[i:i + 2], 16) for i in (0, 2, 4))
    return g > r + 40 and g > b + 40


@check("C01-07")
def highlight_shading(orig, out):
    """“黄色突出显示”行示例应变绿色；探针内有一处文字新增了字符底纹（标签等非示例文字）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    pars = paragraphs(out.probe("C01-07"))
    y = find_by_label(pars, "黄色突出显示")
    if y is None:
        return Result("无法判定", "找不到“黄色突出显示”行")
    green = False
    for r in body_runs(y):
        hl = val(eff_rpr(out, y, r, "w:highlight"))
        shd = rpr(r, "w:shd")
        if hl in ("green", "darkGreen") or (shd is not None and _greenish(attr(shd, "fill"))):
            green = True
    extra = []
    for i, p in enumerate(pars):
        body = body_runs(p) if i >= 2 else []
        extra += [text(r) for r in runs(p) if _shd_visible(r) and not any(r is b for b in body)]
    note = f"黄色行示例{'已' if green else '未'}变绿色；新增字符底纹的文字：{'、'.join(extra[:2]) or '无'}"
    return Result("保留" if green and extra else "部分" if green or extra else "未体现", note)


@check("C01-09")
def emphasis(orig, out):
    """应有文字新增着重号（w:em，含标题与判定行），或把已有着重号换了类型.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    def em(doc):
        c = Counter()
        for p in paragraphs(doc.probe("C01-09")):
            for r in runs(p):
                kind = val(rpr(r, "w:em"))
                if kind and kind != "none":
                    c.update((ch, kind) for ch in norm(text(r)))
        return c
    o, n = em(orig), em(out)
    new = n - o
    if not new:
        return Result("未体现", "没有新增或改类型的着重号")
    old_chars = {ch for ch, _ in o}
    fresh = {ch for ch, _ in new if ch not in old_chars}
    kinds = sorted({k for _, k in new})
    if fresh:
        return Result("保留", f"新增 {sum(new.values())} 个字着重号，类型 {','.join(kinds)}")
    return Result("部分", f"只把已有着重号文字改了类型（{','.join(kinds)}），没有给新文字加")
