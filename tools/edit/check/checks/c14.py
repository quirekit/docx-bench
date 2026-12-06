"""C14 中文特殊排版."""
from collections import Counter

from ..docx import q, text, val
from ..registry import Result, check
from ._c08_15 import slice_fields


def _ruby(els):
    """Ruby (拼音) items of a slice.

    @param els Probe slice.
    @returns (base text, ruby text, size in half-points as str or None) per w:ruby.
    """
    out = []
    for el in els:
        for r in el.iter(q("w:ruby")):
            rt = r.find(q("w:rt"))
            base = r.find(q("w:rubyBase"))
            size = val(r.find(f"{q('w:rubyPr')}/{q('w:hps')}"))
            if size is None and rt is not None:
                size = val(next(iter(rt.iter(q("w:sz"))), None))
            out.append(("".join(text(base).split()) if base is not None else "", "".join(text(rt).split()) if rt is not None else "", size))
    return out


@check("C14-01")
def pinyin_text_size(orig, out):
    """某处拼音文字改变，并且拼音字号（hps 或拼音文字的 sz）改变.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = _ruby(orig.probe("C14-01")), _ruby(out.probe("C14-01"))
    if not b:
        eq = [f for f in slice_fields(out.probe("C14-01")) if f["instr"].upper().startswith("EQ")]
        if eq:
            return Result("无法判定", f"拼音被写成 {len(eq)} 个 EQ 域而不是 w:ruby，只能比对域文本，无法确认是否改过")
        return Result("未体现", f"导出里没有任何拼音（原 {len(a)} 处），拼音丢失")
    new_rt = list((Counter(x[1] for x in b) - Counter(x[1] for x in a)).elements())
    sizes_a, sizes_b = Counter(x[2] for x in a), Counter(x[2] for x in b)
    new_size = [s for s in sizes_b if s not in sizes_a]
    note = f"拼音 {len(a)}→{len(b)} 处；新的拼音文字 {new_rt[:3] or '无'}；新的拼音字号（半磅）{new_size or '无'}"
    if len(new_rt) > 2:
        return Result("部分", note + "；同时有多处拼音文字改变，像是导出把原拼音改坏了")
    if new_rt and new_size:
        return Result("保留", note)
    return Result("部分" if new_rt or new_size else "未体现", note)
