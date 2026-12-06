"""C07 表格."""
import re

from ..docx import Docx, q, text, val
from ..registry import Result, check
from ._util import layout, merge_signature, num, tables


def _summary(done: dict[str, bool], desc: str) -> Result:
    """按各动作是否体现汇总判定：全部为保留，部分为部分，否则未体现.

    @param done 动作名到是否体现.
    @param desc 说明前缀.
    @returns 检查结果.
    """
    hit = [k for k, v in done.items() if v]
    miss = [k for k, v in done.items() if not v]
    if not miss:
        return Result("保留", desc)
    if hit:
        return Result("部分", f"{desc}；已体现 {'、'.join(hit)}，缺 {'、'.join(miss)}")
    return Result("未体现", desc)


@check("C07-01")
def merge_split(orig: Docx, out: Docx) -> Result:
    """原有的合并单元格应有被拆开的（横向或纵向合并签名减少），且应出现原来没有的横向合并.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    a, b = tables(orig, "C07-01"), tables(out, "C07-01")
    if not a or not b:
        return Result("无法判定", "找不到表格")
    (h0, v0), (h1, v1) = merge_signature(a[0]), merge_signature(b[0])
    split = (h0 - h1) or (v0 - v1)
    merged = h1 - h0
    desc = f"横向合并 {len(h0)}→{len(h1)} 处，纵向合并格 {len(v0)}→{len(v1)}；拆开 {len(h0 - h1) + len(v0 - v1)} 处，新合并 {sorted(merged)[:2]}"
    return _summary({"拆分合并格": bool(split), "合并两个横向单元格": bool(merged)}, desc)


def _header_rows(tbl) -> int:
    """表格里带 w:tblHeader 的行数.

    @param tbl 表格元素.
    @returns 行数.
    """
    return sum(1 for tr in tbl.findall(q("w:tr")) if tr.find(f"{q('w:trPr')}/{q('w:tblHeader')}") is not None)


@check("C07-02")
def repeat_header(orig: Docx, out: Docx) -> Result:
    """标题行下方应多出一行；标题行重复开关往返后可能仍开启，故只在关闭或行数变化时判定改动.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    a, b = tables(orig, "C07-02"), tables(out, "C07-02")
    if not a or not b:
        return Result("无法判定", "找不到表格")
    ra, rb = layout(a[0]), layout(b[0])
    head = [[c["text"] for c in r] for r in ra[:2]]
    inserted = len(rb) > len(ra) and [[c["text"] for c in r] for r in rb[:2]] == head
    h0, h1 = _header_rows(a[0]), _header_rows(b[0])
    desc = f"行数 {len(ra)}→{len(rb)}；标题行重复的行数 {h0}→{h1}"
    if inserted and h1 > h0 + 1:
        return Result("部分", desc + "；几乎所有行都被标成标题行，重复标题行设置异常")
    if inserted:
        tail = "，已关闭" if h1 < h0 else "，最终仍开启（关闭再开启的往返无法由 XML 区分）"
        return Result("保留", desc + tail)
    if h1 != h0:
        return Result("部分", desc + "；标题行重复已改但没有新插入的行")
    return Result("未体现", desc)


def _diag(tbl, last: bool) -> bool:
    """表头单元格是否带斜线边框.

    @param tbl 表格元素.
    @param last 为 True 取最后一行首格的右上到左下斜线，否则取首格的左上到右下斜线.
    @returns 存在且线型不是 nil/none 时为 True.
    """
    rows = layout(tbl)
    tc = rows[-1][0]["tc"] if last else rows[0][0]["tc"]
    node = tc.find(f"{q('w:tcPr')}/{q('w:tcBorders')}/{q('w:tr2bl' if last else 'w:tl2br')}")
    return node is not None and val(node) not in ("nil", "none")


@check("C07-05")
def diagonal_header(orig: Docx, out: Docx) -> Result:
    """斜线表头首格的文字应被改动，且左上到右下的斜线应被删除（另一条斜线保留，以区别于导入时整体丢失）.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    a, b = tables(orig, "C07-05"), tables(out, "C07-05")
    if not a or not b:
        return Result("无法判定", "找不到表格")
    text_ok = layout(a[0])[0][0]["text"] != layout(b[0])[0][0]["text"]
    tl, tr = _diag(b[0], False), _diag(b[0], True)
    if not tl and not tr:
        return Result("部分" if text_ok else "未体现", f"首格文字{'已改' if text_ok else '未改'}；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条")
    desc = f"首格文字{'已改' if text_ok else '未改'}；左上斜线{'仍在' if tl else '已删'}，右上斜线{'仍在' if tr else '已丢'}"
    return _summary({"改表头文字": text_ok, "删除斜线": not tl}, desc)


def _cell_props(tbl):
    """逐格的有效边距、垂直对齐与文字方向.

    @param tbl 表格元素.
    @returns {(行, 格): (上, 左, 下, 右, 垂直对齐, 文字方向)}.
    """
    def side(parent, name, default):
        n = parent.find(q(f"w:{name}")) if parent is not None else None
        return num(val(n, "w:w"), default) if n is not None else default
    default_mar = tbl.find(f"{q('w:tblPr')}/{q('w:tblCellMar')}")
    out = {}
    for ri, row in enumerate(layout(tbl)):
        for ci, c in enumerate(row):
            tp = c["tc"].find(q("w:tcPr"))
            mar = tp.find(q("w:tcMar")) if tp is not None else None
            sides = tuple(side(mar, n, side(default_mar, n, 0 if n in ("top", "bottom") else 108)) if mar is not None
                          else side(default_mar, n, 0 if n in ("top", "bottom") else 108)
                          for n in ("top", "left", "bottom", "right"))
            va = tp.find(q("w:vAlign")) if tp is not None else None
            td = tp.find(q("w:textDirection")) if tp is not None else None
            out[(ri, ci)] = sides + (val(va) or "top", val(td) or "lrTb")
    return out


@check("C07-06")
def cell_margin_align_direction(orig: Docx, out: Docx) -> Result:
    """逐格比较：有效单元格边距（容差 10 缇）、垂直对齐、文字方向三项都应有单元格与原文件不同.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    ta, tb = tables(orig, "C07-06"), tables(out, "C07-06")
    if len(ta) != len(tb) or not ta:
        return Result("无法判定", "表格数量与原文件不同")
    chg = {"边距": 0, "垂直对齐": 0, "文字方向": 0}
    for x, y in zip(ta, tb):
        pa, pb = _cell_props(x), _cell_props(y)
        for k in pa.keys() & pb.keys():
            if any(abs(i - j) > 10 for i, j in zip(pa[k][:4], pb[k][:4])):
                chg["边距"] += 1
            chg["垂直对齐"] += pa[k][4] != pb[k][4]
            chg["文字方向"] += pa[k][5] != pb[k][5]
    desc = "变化的单元格数：" + "，".join(f"{k} {v}" for k, v in chg.items())
    return _summary({k: v > 0 for k, v in chg.items()}, desc)


@check("C07-07")
def column_width_autofit(orig: Docx, out: Docx) -> Result:
    """固定列宽表格的 tblGrid 列宽应变化，且表格布局应不再是 fixed（根据内容调整）.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    a, b = tables(orig, "C07-07"), tables(out, "C07-07")
    if not a or not b:
        return Result("无法判定", "找不到表格")
    grid = lambda t: [num(val(g, "w:w"), 0) for g in t.find(q("w:tblGrid"))]
    lay = lambda t: val(t.find(f"{q('w:tblPr')}/{q('w:tblLayout')}"), "w:type") or "autofit"
    ga, gb = grid(a[0]), grid(b[0])
    widths = len(ga) == len(gb) and any(abs(x - y) > 30 for x, y in zip(ga, gb))
    auto = lay(a[0]) == "fixed" and lay(b[0]) != "fixed"
    return _summary({"改列宽": widths, "改为根据内容调整": auto}, f"列宽 {ga}→{gb}；布局 {lay(a[0])}→{lay(b[0])}")


def _cell_fmt(tbl):
    """逐格的边框与底纹签名.

    @param tbl 表格元素.
    @returns {(行, 格): (边框集合, 底纹填充色)}.
    """
    out = {}
    for ri, row in enumerate(layout(tbl)):
        for ci, c in enumerate(row):
            tp = c["tc"].find(q("w:tcPr"))
            bd = tp.find(q("w:tcBorders")) if tp is not None else None
            sides = frozenset((s.tag.split("}")[1], val(s), val(s, "w:sz"), (val(s, "w:color") or "").lower())
                              for s in (bd if bd is not None else []) if val(s) not in (None, "nil", "none"))
            shd = tp.find(q("w:shd")) if tp is not None else None
            fill = (val(shd, "w:fill") or "").lower() if shd is not None else ""
            out[(ri, ci)] = (sides, "" if fill in ("auto", "ffffff") else fill)
    return out


@check("C07-09")
def border_shading(orig: Docx, out: Docx) -> Result:
    """应有单元格的边框与底纹和原文件不同（变化的单元格数写进说明，导出归一化会让变化格数偏多）.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    ta, tb = tables(orig, "C07-09"), tables(out, "C07-09")
    if not ta or not tb:
        return Result("无法判定", "找不到表格")
    pa, pb = _cell_fmt(ta[0]), _cell_fmt(tb[0])
    keys = pa.keys() & pb.keys()
    bd = [k for k in keys if pa[k][0] != pb[k][0]]
    sh = [k for k in keys if pa[k][1] != pb[k][1]]
    def tblb(t):
        n = t.find(f"{q('w:tblPr')}/{q('w:tblBorders')}")
        return sorted((s.tag.split("}")[1], val(s), val(s, "w:sz")) for s in (list(n) if n is not None else []))
    desc = f"边框变化的单元格 {len(bd)} 个，底纹变化 {len(sh)} 个；表格级边框{'有' if tblb(ta[0]) != tblb(tb[0]) else '无'}变化"
    return _summary({"单元格边框": bool(bd), "单元格底纹": bool(sh)}, desc)


def _find_table(d: Docx, label: str):
    """首格文字含某标签的表格.

    @param d 文档包.
    @param label 首格文字片段.
    @returns 表格元素或 None.
    """
    return next((t for t in tables(d, "C07-10") if label in layout(t)[0][0]["text"]), None)


@check("C07-10")
def table_align_indent(orig: Docx, out: Docx) -> Result:
    """居中表格应变为右对齐（表格级 jc 为 right，行级 jc 不能仍为 center），左缩进表格的 tblInd 应变化.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    c0, c1 = _find_table(orig, "居中"), _find_table(out, "居中")
    i0, i1 = _find_table(orig, "左缩进"), _find_table(out, "左缩进")
    if None in (c0, c1, i0, i1):
        return Result("无法判定", "找不到居中表格或左缩进表格")
    jc = lambda t: val(t.find(f"{q('w:tblPr')}/{q('w:jc')}")) or "left"
    rowjc = lambda t: {val(r.find(f"{q('w:trPr')}/{q('w:jc')}")) for r in t.findall(q("w:tr"))} - {None}
    ind = lambda t: num(val(t.find(f"{q('w:tblPr')}/{q('w:tblInd')}"), "w:w"), 0)
    right = jc(c1) in ("right", "end")
    clash = bool(rowjc(c1) - {"right", "end"})
    desc = f"居中表格 jc {jc(c0)}→{jc(c1)}（行级 {sorted(rowjc(c1)) or '无'}）；左缩进 {ind(i0)}→{ind(i1)}"
    res = _summary({"改为右对齐": right, "修改左缩进": abs(ind(i0) - ind(i1)) > 10}, desc)
    if right and clash and res.verdict == "保留":
        return Result("部分", desc + "；行级 jc 仍与表格级冲突")
    return res


def _label(t) -> set[str]:
    """表格里形如“2-3”的单元格标签.

    @param t 表格元素.
    @returns 标签集合.
    """
    out = set()
    for row in layout(t):
        for c in row:
            m = re.match(r"\s*(\d-\d)", c["text"])
            if m:
                out.add(m.group(1))
    return out


@check("C07-11")
def irregular_table(orig: Docx, out: Docx) -> Result:
    """tblGrid 列数应增加（插入一列），且原有“行-列”标签的单元格应有被删除的（删除一个单元格）.

    @param orig 原探针文档.
    @param out 产品导出.
    @returns 检查结果.
    """
    a, b = tables(orig, "C07-11"), tables(out, "C07-11")
    if not a or not b:
        return Result("无法判定", "找不到表格")
    n0, n1 = len(a[0].find(q("w:tblGrid"))), len(b[0].find(q("w:tblGrid")))
    gone = _label(a[0]) - _label(b[0])
    desc = f"网格列数 {n0}→{n1}；消失的单元格 {sorted(gone) or '无'}"
    return _summary({"插入一列": n1 > n0, "删除一个单元格": bool(gone)}, desc)
