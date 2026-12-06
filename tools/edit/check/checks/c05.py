"""C05 页面与分节."""
from ..docx import Docx, NS, q, text, val
from ..registry import Result, check
from ._util import effective_refs, has_image, num, para_sect, slice_sects, watermark_texts

A4 = (11906, 16838)


def _size(sect):
    """读取节的纸张宽高（缇）.

    @param sect 节属性.
    @returns (宽, 高)，缺失时为 None.
    """
    pg = sect.find(q("w:pgSz")) if sect is not None else None
    if pg is None:
        return None
    return num(val(pg, "w:w")), num(val(pg, "w:h"))


def _is_a4(size, portrait=True):
    """纸张是否为 A4（容差 40 缇）.

    @param size (宽, 高).
    @param portrait 是否要求纵向.
    @returns 符合时为 True.
    """
    if not size or None in size:
        return False
    w, h = size if portrait else size[::-1]
    return abs(w - A4[0]) <= 40 and abs(h - A4[1]) <= 40


@check("C05-01")
def paper_orientation(orig: Docx, out: Docx) -> Result:
    """横向节应变为 A4 纵向，B5 节应变为 A4（按节内文字定位各节的 pgSz）.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    land = _size(para_sect(out, "C05-01", "第 2 页"))
    b5 = _size(para_sect(out, "C05-01", "第 3 页"))
    if land is None or b5 is None:
        return Result("无法判定", "找不到第 2 页或第 3 页所在节的 pgSz")
    o_land = _size(para_sect(orig, "C05-01", "第 2 页"))
    ok_land = land[0] is not None and land[0] < land[1]
    ok_b5 = _is_a4(b5)
    desc = f"横向节现为 {land[0]}×{land[1]}，B5 节现为 {b5[0]}×{b5[1]}"
    if ok_land and ok_b5:
        return Result("保留", desc + "（纵向、A4）")
    if ok_land or ok_b5:
        return Result("部分", desc + ("；仅横向改纵向" if ok_land else "；仅 B5 改 A4"))
    return Result("未体现", desc + (f"，与原文件相同" if land == o_land else ""))


def _gutter_at_top(d: Docx) -> bool:
    """文档设置里是否启用“装订线在上”.

    @param d 文档包.
    @returns 启用时为 True.
    """
    s = d.xml("word/settings.xml")
    n = s.find(q("w:gutterAtTop")) if s is not None else None
    return n is not None and val(n) not in ("0", "false", "off")


@check("C05-02")
def margins_gutter(orig: Docx, out: Docx) -> Result:
    """页边距（上下左右任一）应变化，且装订线位置（settings 的 gutterAtTop）应变化；只改装订线宽度判部分.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    def mar(d):
        m = d.section_of("C05-02").find(q("w:pgMar"))
        return {k: num(val(m, f"w:{k}"), 0) for k in ("top", "right", "bottom", "left", "gutter")} if m is not None else None
    a, b = mar(orig), mar(out)
    if a is None or b is None:
        return Result("无法判定", "节中没有 pgMar")
    margin = [k for k in ("top", "right", "bottom", "left") if abs(a[k] - b[k]) > 5]
    pos = _gutter_at_top(orig) != _gutter_at_top(out)
    width = b["gutter"] > 0 and abs(a["gutter"] - b["gutter"]) > 5
    desc = f"边距变化 {','.join(margin) or '无'}；装订线宽 {a['gutter']}→{b['gutter']}，位置在上={_gutter_at_top(out)}"
    if margin and pos:
        return Result("保留", desc)
    if margin or pos or width:
        miss = []
        if not margin:
            miss.append("边距未改")
        if not pos:
            miss.append("装订线位置未改")
        return Result("部分", desc + "（" + "、".join(miss) + "）")
    return Result("未体现", "边距与装订线都与原文件相同")


@check("C05-03")
def section_type(orig: Docx, out: Docx) -> Result:
    """下一页类型的节应减少、连续类型增加；奇数页类型的节应多出一个.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    def count(d):
        c = {}
        for s in slice_sects(d, "C05-03"):
            c[_stype(s)] = c.get(_stype(s), 0) + 1
        return c
    a, b = count(orig), count(out)
    changed = b.get("nextPage", 0) < a.get("nextPage", 0) and b.get("continuous", 0) > a.get("continuous", 0)
    added = b.get("oddPage", 0) > a.get("oddPage", 0)
    desc = f"节类型统计 {a}→{b}"
    if changed and added:
        return Result("保留", desc)
    if changed or added:
        return Result("部分", desc + ("；已有下一页节未改连续" if added else "；没有新增奇数页分节符"))
    return Result("未体现", desc)


@check("C05-04")
def columns(orig: Docx, out: Docx) -> Result:
    """两栏节应为三栏、分隔线状态应翻转（栏数未变时的分隔线丢失按导出损失处理）、栏内应多出分栏符（w:br type=column）.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    def info(d):
        sects = slice_sects(d, "C05-04")
        s = sects[1] if len(sects) >= 3 else None
        c = s.find(q("w:cols")) if s is not None else None
        n = num(val(c, "w:num"), 1) if c is not None else None
        sep = val(c, "w:sep") in ("1", "true", "on") if c is not None else None
        brk = sum(1 for b in (e for el in d.probe("C05-04") for e in el.iter(q("w:br"))) if val(b, "w:type") == "column")
        return n, sep, brk
    (n0, s0, b0), (n1, s1, b1) = info(orig), info(out)
    if n1 is None:
        return Result("无法判定", "导出里找不到原两栏节")
    done = {"三栏": n1 == 3, "关闭分隔线": s1 != s0 and n1 != n0, "分栏符": b1 > b0}
    desc = f"栏数 {n0}→{n1}，分隔线 {s0}→{s1}，分栏符 {b0}→{b1}"
    hit = [k for k, v in done.items() if v]
    if len(hit) == 3:
        return Result("保留", desc)
    if hit:
        return Result("部分", desc + f"；已体现 {'、'.join(hit)}")
    return Result("未体现", desc)


@check("C05-05")
def doc_grid(orig: Docx, out: Docx) -> Result:
    """文档网格应为每行 30 字、每页 24 行（由 linePitch 与 charSpace 结合版心换算）.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    def grid(d):
        s = d.section_of("C05-05")
        g, pg, m = (s.find(q(t)) for t in ("w:docGrid", "w:pgSz", "w:pgMar"))
        return g, pg, m
    og, opg, om = grid(orig)
    g, pg, m = grid(out)
    if g is None:
        return Result("未体现", "导出的节没有 docGrid")
    def width(pg, m):
        return (num(val(pg, "w:w")) - num(val(m, "w:left")) - num(val(m, "w:right"))) / 20
    base = width(opg, om) / 28 - num(val(og, "w:charSpace"), 0) / 4096
    pitch = num(val(g, "w:linePitch"), 0) or 1
    lines = round((num(val(pg, "w:h")) - num(val(m, "w:top")) - num(val(m, "w:bottom"))) / pitch)
    chars = round(width(pg, m) / (base + num(val(g, "w:charSpace"), 0) / 4096))
    desc = f"换算为每行 {chars} 字、每页 {lines} 行"
    ok = [chars == 30, lines == 24]
    if all(ok):
        return Result("保留", desc)
    if any(ok):
        return Result("部分", desc)
    return Result("未体现", desc + ("，与原文件相同" if val(g, "w:linePitch") == val(og, "w:linePitch") and val(g, "w:charSpace") == val(og, "w:charSpace") else ""))


def _wm(d: Docx, sect):
    """某节生效页眉页脚里的文字水印文字集合与是否带图片水印.

    @param d 文档包.
    @param sect 节属性.
    @returns (文字集合, 是否有图片).
    """
    texts, img = set(), False
    for part in effective_refs(d, sect).values():
        if part is not None:
            texts |= watermark_texts(part)
            img = img or has_image(part)
    return texts, img


@check("C05-09")
def watermark(orig: Docx, out: Docx) -> Result:
    """文字水印页的水印文字应被改掉，图片水印页的图片水印应消失，且图片水印页不应被叠加文字水印.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    so, sn = slice_sects(orig, "C05-09"), slice_sects(out, "C05-09")
    if len(so) < 2 or len(sn) < 2:
        return Result("无法判定", "找不到文字水印页与图片水印页两个节")
    t0, _ = _wm(orig, so[0])
    t1, i1 = _wm(out, sn[0])
    t2, i2 = _wm(out, sn[1])
    text_ok = bool(t1) and t1 != t0
    img_ok = not i2
    side = bool(t2)
    desc = f"文字水印 {sorted(t0)}→{sorted(t1)}；图片页{'仍有' if i2 else '无'}图片水印" + ("，且被叠加了文字水印" if side else "")
    if text_ok and img_ok and not side:
        return Result("保留", desc)
    if text_ok or img_ok:
        why = "" if text_ok else "（文字水印没有改成新文字）"
        return Result("部分", desc + why)
    return Result("未体现", desc)
