"""C13 公式."""
import difflib
import re
from collections import Counter

from ..docx import paragraphs, q, text
from ..registry import Result, check
from ._c08_15 import formula_els, formulas, linear


def _changes(a: list[str], b: list[str]) -> list[tuple[str, str]]:
    """Formulas that disappeared paired with those that appeared (same order, best similarity).

    @param a Original formula strings.
    @param b Exported formula strings.
    @returns (old, new) pairs of changed formulas; unmatched removals pair with an empty string.
    """
    gone, new = list((Counter(a) - Counter(b)).elements()), list((Counter(b) - Counter(a)).elements())
    out = []
    for o in gone:
        best = max(new, key=lambda n: difflib.SequenceMatcher(None, o, n).ratio(), default="")
        if best:
            new.remove(best)
        out.append((o, best))
    out.extend(("", n) for n in new)
    return out


def _lost(a, b):
    """Whether the export lost formulas (fewer than the original, or none at all).

    @param a Original formulas.
    @param b Exported formulas.
    @returns True when formulas were lost.
    """
    return len(b) < len(a)


@check("C13-01")
def inline_letter(orig, out):
    """某个行内公式里改了一个字母（线性文字相近但不同），公式个数与结构保留.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = formulas(orig.probe("C13-01")), formulas(out.probe("C13-01"))
    if not b:
        return Result("未体现", f"导出里没有 OMML 公式（原 {len(a)} 个），公式丢失或变成图片/文字")
    ch = [(o, n) for o, n in _changes(a, b) if o and n and difflib.SequenceMatcher(None, o, n).ratio() > 0.5]
    note = f"公式 {len(a)}→{len(b)} 个；改动 {[(o, n) for o, n in ch][:2] or '无'}"
    if ch and not _lost(a, b):
        return Result("保留", note)
    return Result("部分" if ch else "未体现", note + ("；有公式丢失" if _lost(a, b) else ""))


def _numbers(d, pid):
    """Equation numbers ``(N)`` at the end of paragraphs that hold a formula and a tab.

    @param d Package.
    @param pid Probe id.
    @returns Numbers in order.
    """
    out = []
    for p in paragraphs(d.probe(pid)):
        t = text(p)
        if "\t" in t and list(p.iter(q("m:oMath"))) or re.search(r"\t\s*\(\d+\)\s*$", t):
            m = re.search(r"\((\d+)\)\s*$", t)
            if m:
                out.append(m.group(1))
    return out


@check("C13-02")
def display_formula_number(orig, out):
    """显示公式的内容有改动，并且公式编号（右侧 (N)）有改动.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = formulas(orig.probe("C13-02")), formulas(out.probe("C13-02"))
    na, nb = _numbers(orig, "C13-02"), _numbers(out, "C13-02")
    if not b:
        return Result("未体现", f"导出里没有 OMML 公式（原 {len(a)} 个）")
    ch = [(o, n) for o, n in _changes(a, b) if o and n]
    num = na != nb
    note = f"公式内容改动 {ch[:1] or '无'}；编号 {na}→{nb}"
    if ch and num:
        return Result("保留", note)
    return Result("部分" if ch or num else "未体现", note)


def _els(root, tag):
    """Descendants with a tag that are not nested in the same tag.

    @param root Element list.
    @param tag Prefixed tag.
    @returns Elements.
    """
    return [e for r in root for e in r.iter(q(tag))]


@check("C13-03")
def fraction_radical(orig, out):
    """某个分式的分子有改动，并且某个根式补上了次数（m:deg 非空）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    ea, eb = formula_els(orig.probe("C13-03")), formula_els(out.probe("C13-03"))
    if not eb:
        return Result("未体现", f"导出里没有 OMML 公式（原 {len(ea)} 个）")
    num = lambda es: Counter(linear(n) for e in es for f in e.iter(q("m:f")) for n in f.findall(q("m:num")))
    deg = lambda es: sum(1 for e in es for r in e.iter(q("m:rad")) if r.find(q("m:deg")) is not None and linear(r.find(q("m:deg"))).strip())
    new_num = list((num(eb) - num(ea)).elements())
    da, db = deg(ea), deg(eb)
    note = f"出现新的分子 {new_num[:2] or '无'}；有次数的根式 {da}→{db}"
    if new_num and db > da:
        return Result("保留", note)
    return Result("部分" if new_num or db > da else "未体现", note)


@check("C13-04")
def matrix_piecewise(orig, out):
    """矩阵中某个元素有改动（行列数不变），并且分段函数 f(x) 的行数增加（方程组 eqArr 或矩阵写法均计）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    ea, eb = formula_els(orig.probe("C13-04")), formula_els(out.probe("C13-04"))
    if not eb:
        return Result("未体现", f"导出里没有 OMML 公式（原 {len(ea)} 个）")
    def rows_of(es, mark):
        for e in es:
            if linear(e).startswith(mark):
                eq = [len(x.findall(q("m:e"))) for x in e.iter(q("m:eqArr"))]
                mt = [len(x.findall(q("m:mr"))) for x in e.iter(q("m:m"))]
                return (eq or mt or [0])[0]
        return None
    cells = lambda es: [[linear(c) for r in m.findall(q("m:mr")) for c in r.findall(q("m:e"))] for e in es if linear(e).startswith("A=") for m in e.iter(q("m:m"))]
    ma, mb = cells(ea), cells(eb)
    elem = bool(ma and mb and len(ma[0]) == len(mb[0]) and ma[0] != mb[0])
    ra, rb = rows_of(ea, "f(x)"), rows_of(eb, "f(x)")
    more = bool(ra and rb and rb > ra)
    note = f"矩阵元素{'有' if elem else '无'}改动（{len(ma[0]) if ma else 0}→{len(mb[0]) if mb else 0} 个单元）；分段函数行数 {ra}→{rb}（eqArr 或矩阵写法均计）"
    if elem and more:
        return Result("保留", note)
    return Result("部分" if elem or more else "未体现", note)


@check("C13-05")
def integral_limits(orig, out):
    """积分（∫）的上限或下限被修改.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    ea, eb = formula_els(orig.probe("C13-05")), formula_els(out.probe("C13-05"))
    if not eb:
        return Result("未体现", f"导出里没有 OMML 公式（原 {len(ea)} 个）")
    lim = lambda es: [(linear(n.find(q("m:sub"))), linear(n.find(q("m:sup")))) for e in es for n in e.iter(q("m:nary"))
                      if n.find(q("m:sub")) is not None and n.find(q("m:sup")) is not None]
    la, lb = lim(ea), lim(eb)
    new = list((Counter(lb) - Counter(la)).elements())
    note = f"n 元运算符 {len(la)}→{len(lb)} 个；新的上下限 {new[:2] or '无'}"
    if new and len(lb) >= len(la):
        return Result("保留", note)
    return Result("部分" if new else "未体现", note)


def _object_state(d):
    """Position and kind of the legacy equation object (a picture-like object) in the C13-06 slice.

    @param d Package.
    @returns (text length before the object in its paragraph, object count, formula count), or None when no object.
    """
    els = d.probe("C13-06")
    objs = [e for el in els for e in el.iter(q("w:pict"), q("w:drawing"), q("w:object"))]
    n_omml = len(formulas(els))
    if not objs:
        return None if not n_omml else (-1, 0, n_omml)
    obj = objs[0]
    par = next(obj.iterancestors(q("w:p")))
    before = 0
    for e in par.iter():
        if e is obj:
            break
        if e.tag in (q("w:t"), q("m:t")):
            before += len(e.text or "")
    return before, len(objs), n_omml


@check("C13-06")
def legacy_equation_object(orig, out):
    """旧式公式对象仍在导出里，并且位置（所在段落中的文字偏移）或内容（改成 OMML）有变化；位置没变时无法判定.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = _object_state(orig), _object_state(out)
    if b is None:
        return Result("未体现", "导出里找不到旧式公式对象（预览图丢失）")
    if b[2] > 0 and b[1] == 0:
        return Result("保留", f"旧式对象已被改写成 {b[2]} 个 OMML 公式")
    if b[1] < a[1]:
        return Result("部分", "对象数量减少")
    if b[0] != a[0]:
        return Result("保留", f"对象在段落中的位置变化（前文 {a[0]}→{b[0]} 字）；预览图仍在，内容未改（样本预期不可编辑）")
    return Result("无法判定", "对象仍在原位且未改；XML 看不出是否被选中或点过，只能凭操作记录判断")
