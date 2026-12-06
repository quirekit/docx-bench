"""C08 图片与绘图."""
from ..registry import Result, check
from ._c08_15 import fill_changed, line_changed, pair_shapes, pictures, same_image, shapes, text_added, vml_position


@check("C08-01")
def resize_replace_inline(orig, out):
    """嵌入图片被缩放（extent 变化）且图片内容被替换（颜色不同于原图），并仍为嵌入型.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = pictures(orig, orig.probe("C08-01")), pictures(out, out.probe("C08-01"))
    if len(a) != len(b):
        return Result("部分" if b else "未体现", f"图片数 {len(a)} → {len(b)}")
    resized = [i for i, (x, y) in enumerate(zip(a, b)) if abs(y["cx"] - x["cx"]) > 0.02 * x["cx"]]
    replaced = [i for i, (x, y) in enumerate(zip(a, b)) if y["hash"] is None or not same_image(x, y)]
    lost = [i for i, y in enumerate(b) if y["hash"] is None]
    if lost:
        return Result("未体现", f"第 {lost[0] + 1} 张图片丢失（无图片内容）")
    both = [i for i in resized if i in replaced]
    if both:
        return Result("保留", f"第 {both[0] + 1} 张图片已缩放并换图")
    if resized and replaced:
        return Result("部分", f"缩放的是第 {resized[0] + 1} 张、换图的是第 {replaced[0] + 1} 张，不是同一张")
    if resized:
        return Result("部分", "图片已缩放，但图片内容未更换")
    if replaced:
        return Result("部分", "图片已换图，但尺寸未变")
    return Result("未体现", "图片尺寸与内容均同原文件")


def _moved(a: list[dict], b: list[dict]) -> list[int]:
    """Indexes of anchored pictures whose position or size differs, ignoring a uniform frame conversion.

    @param a Original pictures.
    @param b Exported pictures, same count.
    @returns Indexes of pictures that moved or resized.
    """
    def num(p, k):
        v = p[k]
        return int(v[1]) if v and v[2] == "posOffset" and v[1].lstrip("-").isdigit() else None
    shifts = [num(y, "posH") - num(x, "posH") for x, y in zip(a, b)
              if num(x, "posH") is not None and num(y, "posH") is not None and x["posH"][0] != y["posH"][0]]
    shift = shifts[0] if shifts and len(set(shifts)) == 1 else 0
    out = []
    for i, (x, y) in enumerate(zip(a, b)):
        if x["kind"] != "anchor" or y["kind"] != "anchor":
            continue
        for k in ("posH", "posV"):
            nx, ny = num(x, k), num(y, k)
            if nx is not None and ny is not None:
                if abs(ny - nx - (shift if k == "posH" and x[k][0] != y[k][0] else 0)) > 20000:
                    out.append(i)
            elif (x[k] and y[k]) and (x[k][1] != y[k][1] or (nx is None) != (ny is None)):
                out.append(i)
        if abs(x["cx"] - y["cx"]) > 0.02 * x["cx"]:
            out.append(i)
    return sorted(set(out))


@check("C08-02")
def wrap_and_drag(orig, out):
    """第一张四周型图片改为上下型环绕（wrapTopAndBottom），且至少一张浮动图片的位置变化.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = pictures(orig, orig.probe("C08-02")), pictures(out, out.probe("C08-02"))
    if not b or len(a) != len(b):
        return Result("无法判定", f"图片数 {len(a)} → {len(b)}，无法逐张对应")
    wrap_ok = b[0]["kind"] == "anchor" and b[0]["wrap"] == "wrapTopAndBottom"
    moved = _moved(a, b)
    note = f"第一张图环绕 {b[0]['wrap'] or '嵌入型'}；位置/尺寸变化的图片 {[i + 1 for i in moved] or '无'}（仅比较 XML 偏移，重排效果无法判断）"
    if wrap_ok and moved:
        return Result("保留", note)
    if wrap_ok or moved:
        return Result("部分", note)
    return Result("未体现", note)


def _compare(orig, out, pid):
    """Pair the shapes of the original and exported probe slices.

    @param orig Original probe document.
    @param out Product export.
    @param pid Probe id.
    @returns (pairs, number of original shapes, number of exported shapes).
    """
    a, b = shapes(orig.probe(pid)), shapes(out.probe(pid))
    return pair_shapes(a, b), len(a), len(b)


def _squash(s: str) -> str:
    """Remove whitespace for text comparison.

    @param s Text.
    @returns Text without whitespace.
    """
    return "".join(s.split())


@check("C08-05")
def shape_fill_line_text(orig, out):
    """某个形状的填充色改变、线型（虚线/粗细/颜色）改变，并且某个形状里新增或改了文字；三项都在为保留.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    pairs, na, nb = _compare(orig, out, "C08-05")
    if not nb:
        return Result("未体现", f"导出里没有形状（原 {na} 个）")
    pairs = [(x, y) for x, y in pairs if y is not None]
    fill = [x["prst"] for x, y in pairs if fill_changed(x, y)]
    line = [x["prst"] for x, y in pairs if line_changed(x, y)]
    txt = [x["prst"] for x, y in pairs if text_added(x, y)]
    got = [n for n, v in (("填充", fill), ("线型", line), ("文字", txt)) if v]
    note = f"形状 {na}→{nb} 个；改变：{'、'.join(got) or '无'}"
    if len(got) == 3:
        return Result("保留", note)
    return Result("部分" if got else "未体现", note + "；缺：" + "、".join(n for n in ("填充", "线型", "文字") if n not in got))


@check("C08-08")
def textbox_text_border(orig, out):
    """文本框内文字有新增，且某个文本框的边框（颜色/粗细/线型）改变.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    pairs, na, nb = _compare(orig, out, "C08-08")
    pairs = [(x, y) for x, y in pairs if y is not None and (x["text"] or y["text"])]
    if not pairs:
        return Result("未体现", f"导出里找不到文本框（原 {na} 个，导出 {nb} 个）")
    txt = [x for x, y in pairs if text_added(x, y)]
    line = [x for x, y in pairs if line_changed(x, y) or (x["line"] == "none" and y["line"] not in ("none", None) and (y["width"] or 0) >= 1.0)]
    note = f"文本框 {na}→{nb} 个；文字变化 {len(txt)} 处，边框变化 {len(line)} 处"
    if txt and line:
        return Result("保留", note)
    return Result("部分" if txt or line else "未体现", note)


@check("C08-12")
def vml_shape(orig, out):
    """VML 形状的填充色改变，或位置/大小改变（VML 被改写成 DrawingML 也接受）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    pairs, na, nb = _compare(orig, out, "C08-12")
    if not nb:
        return Result("未体现", f"导出里没有这些形状（原 {na} 个），形状丢失")
    a, b = shapes(orig.probe("C08-12")), shapes(out.probe("C08-12"))
    old = {s["fill"] for s in a}
    fill = sorted({s["fill"] for s in b if s["fill"] not in old and s["fill"] not in (None, "none", "grad")})
    live = [(x, y) for x, y in pairs if y is not None and y["el"].tag == x["el"].tag and x["pos"]]
    moved = [x["prst"] for x, y in live if vml_position(x["pos"]) != vml_position(y["pos"])
             and set(vml_position(x["pos"])) & set(vml_position(y["pos"]))]
    note = f"形状 {na}→{nb} 个；新出现的填充色：{fill or '无'}；VML 位置样式改变：{moved or '无'}（只比较 XML）"
    if fill or moved:
        if nb < na:
            return Result("部分", note + "；改动在，但其余形状在导出中丢失")
        return Result("保留", note)
    return Result("未体现", note)
