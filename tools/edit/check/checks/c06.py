"""C06 页眉页脚与页码."""
import re

from lxml import etree

from ..docx import Docx, q, text, val
from ..registry import Result, check
from ._util import effective_refs, flat, num, slice_sects


def _on(el) -> bool:
    """开关类元素（如 w:titlePg）是否开启.

    @param el 元素或 None.
    @returns 存在且 w:val 不是 0/false/off 时为 True.
    """
    return el is not None and val(el) not in ("0", "false", "off")


def _norm(s: str) -> str:
    """去掉所有空白，便于比较页眉页脚文字.

    @param s 展开后的文字.
    @returns 无空白的文字.
    """
    return "".join(s.split())


def _story(d: Docx, pid: str, i: int, kind: str, which: str = "default") -> str | None:
    """探针第 i 个节生效的页眉/页脚展开文字.

    @param d 文档包.
    @param pid 探针编号.
    @param i 节序号.
    @param kind header 或 footer.
    @param which default、first 或 even.
    @returns 无空白的展开文字；没有该 part 时为 None.
    """
    sects = slice_sects(d, pid)
    if i >= len(sects):
        return None
    part = effective_refs(d, sects[i]).get((kind, which))
    return None if part is None else _norm(flat(part))


@check("C06-01")
def first_page_header(orig: Docx, out: Docx) -> Result:
    """首页页眉文字应被修改，且本节的“首页不同”（titlePg）应关闭.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    sects = slice_sects(out, "C06-01")
    if not sects:
        return Result("无法判定", "找不到探针所在节")
    before = _story(orig, "C06-01", 0, "header", "first")
    first = _story(out, "C06-01", 0, "header", "first")
    default = _story(out, "C06-01", 0, "header", "default")
    off = not _on(sects[0].find(q("w:titlePg")))
    changed = first is not None and first != before and not (off and first == default)
    desc = f"首页页眉文字{'已改' if changed else '未改'}；首页不同{'已关闭' if off else '仍开启'}"
    if changed and off:
        return Result("保留", desc)
    if changed or off:
        extra = "（首页页眉在关闭首页不同后与普通页眉相同，改动未留存）" if off and first == default and first != before else ""
        return Result("部分", desc + extra)
    return Result("未体现", desc)


@check("C06-02")
def odd_even_footer(orig: Docx, out: Docx) -> Result:
    """奇数页（default）与偶数页（even）页脚文字都应与原文件不同，且奇偶页不同开关保留.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    got = {}
    for which, label in (("default", "奇数页"), ("even", "偶数页")):
        a, b = _story(orig, "C06-02", 0, "footer", which), _story(out, "C06-02", 0, "footer", which)
        got[label] = b is not None and b != a
    settings = out.xml("word/settings.xml")
    split = settings is not None and _on(settings.find(q("w:evenAndOddHeaders")))
    desc = "；".join(f"{k}页脚{'已改' if v else '未改'}" for k, v in got.items())
    if all(got.values()):
        return Result("保留" if split else "部分", desc + ("" if split else "；奇偶页不同开关已丢失"))
    if any(got.values()):
        return Result("部分", desc)
    return Result("未体现", desc)


@check("C06-03")
def link_to_previous(orig: Docx, out: Docx) -> Result:
    """断开链接修改后再恢复链接：最终第二节页眉应沿用第一节、两节内容无残留改动（最终状态与原文件相同）.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    pid = "C06-03"
    kinds = [("header", "default"), ("header", "even"), ("footer", "default"), ("footer", "even")]
    leak, split = [], []
    for kind, which in kinds:
        for i in (0, 1):
            a, b = _story(orig, pid, i, kind, which), _story(out, pid, i, kind, which)
            if a is not None and b is not None and a != b:
                leak.append(f"第{i + 1}节{kind}.{which}")
        h0, h1 = _story(out, pid, 0, kind, which), _story(out, pid, 1, kind, which)
        if kind == "header" and h0 != h1:
            split.append(which)
    if len(slice_sects(out, pid)) < 2:
        return Result("无法判定", "导出里找不到两个节")
    if split:
        return Result("部分", "第二节页眉与第一节不同（断开并修改了，但没有恢复链接）")
    if leak:
        return Result("部分", f"链接已恢复，但改动残留在 {'、'.join(leak)}")
    return Result("无法判定", "第二节页眉已沿用第一节且无残留，与原文件相同；XML 无法区分“断开修改再恢复”与“没有操作”，需看操作截图")


def _pgnum(sect):
    """节的页码格式与起始页码.

    @param sect 节属性.
    @returns (格式, 起始值)；没有 pgNumType 时为 ("decimal", None).
    """
    p = sect.find(q("w:pgNumType"))
    if p is None:
        return "decimal", None
    return val(p, "w:fmt") or "decimal", num(val(p, "w:start"))


@check("C06-04")
def page_number_format(orig: Docx, out: Docx) -> Result:
    """罗马数字前言节应改为阿拉伯数字（decimal），且某节的起始页码应与原文件不同.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    so, sn = slice_sects(orig, "C06-04"), slice_sects(out, "C06-04")
    if len(sn) < 2:
        return Result("无法判定", "导出里找不到前言与正文两个节")
    fmt_ok = _pgnum(sn[0])[0] == "decimal"
    starts_o = [_pgnum(s)[1] for s in so]
    starts_n = [_pgnum(s)[1] for s in sn]
    start_ok = starts_o != starts_n
    desc = f"前言节格式 {_pgnum(so[0])[0]}→{_pgnum(sn[0])[0]}，起始页码 {starts_o}→{starts_n}"
    if fmt_ok and start_ok:
        return Result("保留", desc)
    if fmt_ok or start_ok:
        return Result("部分", desc)
    return Result("未体现", desc)


_X_OF_Y = re.compile(r"第\s*\{PAGE\}\s*页\s*共\s*\{NUMPAGES\}\s*页")


@check("C06-05")
def page_x_of_y(orig: Docx, out: Docx) -> Result:
    """页脚里“第 {PAGE} 页 共 {NUMPAGES} 页”的出现次数应比原文件多.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    def stats(d):
        t = "\n".join(flat(p) for s in slice_sects(d, "C06-05") for (k, w), p in effective_refs(d, s).items() if k == "footer" and p is not None)
        return len(_X_OF_Y.findall(t)), t.count("{PAGE}"), t.count("{NUMPAGES}")
    (x0, p0, n0), (x1, p1, n1) = stats(orig), stats(out)
    desc = f"“第 X 页 共 Y 页”{x0}→{x1} 处，PAGE 域 {p0}→{p1}，NUMPAGES 域 {n0}→{n1}"
    if x1 > x0:
        return Result("保留", desc)
    if p1 > p0 or n1 > n0:
        return Result("部分", desc + "；新增了域但没有组成完整的“第 X 页 共 Y 页”")
    return Result("未体现", desc)


def _anchors(root):
    """页眉里浮动图片的锚点位置.

    @param root 页眉 part.
    @returns [(横向参照, 横向偏移或对齐, 纵向参照, 纵向偏移或对齐)].
    """
    out = []
    for a in root.iter(q("wp:anchor")):
        row = []
        for name in ("wp:positionH", "wp:positionV"):
            p = a.find(q(name))
            row += [p.get("relativeFrom"), (p[0].text or "") if len(p) else ""]
        out.append(tuple(row))
    return out


def _moved(a, b) -> bool:
    """两组锚点位置是否不同（偏移容差 5 万 EMU，约 1.4 毫米）.

    @param a 原位置列表.
    @param b 新位置列表.
    @returns 位置或参照系变化时为 True.
    """
    if len(a) != len(b):
        return True
    for x, y in zip(a, b):
        if x[0] != y[0] or x[2] != y[2]:
            return True
        for i in (1, 3):
            nx, ny = num(x[i]), num(y[i])
            if nx is None or ny is None:
                if x[i] != y[i]:
                    return True
            elif abs(nx - ny) > 50000:
                return True
    return False


@check("C06-06")
def header_objects(orig: Docx, out: Docx) -> Result:
    """页眉浮动图片的位置应变化、页眉表格应有单元格文字被修改.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    def part(d):
        s = slice_sects(d, "C06-06")
        return effective_refs(d, s[0]).get(("header", "default")) if s else None
    a, b = part(orig), part(out)
    if b is None:
        return Result("无法判定", "导出里找不到该节的页眉")
    cells = lambda r: [text(c) for c in r.iter(q("w:tc"))]
    moved = _moved(_anchors(a), _anchors(b))
    edited = cells(a) != cells(b)
    desc = f"浮动图片位置{'已变' if moved else '未变'}；表格单元格文字{'已改' if edited else '未改'}"
    if moved and edited:
        return Result("保留", desc)
    if moved or edited:
        return Result("部分", desc)
    return Result("未体现", desc)


def _borders(d: Docx):
    """探针所在节所有页眉里段落边框的集合.

    @param d 文档包.
    @returns {(边, 线型, 粗细, 颜色)}.
    """
    out = set()
    s = slice_sects(d, "C06-07")
    for (k, w), part in (effective_refs(d, s[0]).items() if s else []):
        if k != "header" or part is None:
            continue
        for p in part.iter(q("w:p")):
            if "C06-07" not in text(p) and "页眉距" not in text(p):
                continue
            bdr = p.find(f"{q('w:pPr')}/{q('w:pBdr')}")
            for c in bdr if bdr is not None else []:
                if val(c) not in (None, "nil", "none"):
                    out.add((etree.QName(c).localname, val(c), val(c, "w:sz"), (val(c, "w:color") or "").lower()))
    return out


@check("C06-07")
def header_border_distance(orig: Docx, out: Docx) -> Result:
    """页眉段落边框（任一页眉）应与原文件不同，且页眉距边界（pgMar header）应变化.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    def dist(d):
        s = slice_sects(d, "C06-07")
        m = s[0].find(q("w:pgMar")) if s else None
        return num(val(m, "w:header")) if m is not None else None
    b0, b1 = _borders(orig), _borders(out)
    d0, d1 = dist(orig), dist(out)
    border_ok = b0 != b1
    dist_ok = d0 is not None and d1 is not None and abs(d0 - d1) > 5
    desc = f"页眉边框 {'已变' if border_ok else '未变'}（{sorted(b0)[:1]}→{sorted(b1)[:2]}）；页眉距边界 {d0}→{d1}"
    if border_ok and dist_ok:
        return Result("保留", desc)
    if border_ok or dist_ok:
        return Result("部分", desc)
    return Result("未体现", desc)
