"""C09 图表."""
from ..registry import Result, check
from ._c08_15 import charts


def _all_series(cs: list[dict]) -> list[dict]:
    """Flatten the series of several charts, tagged with the chart index.

    @param cs Chart summaries.
    @returns Series dicts with an ``ci`` key.
    """
    return [dict(s, ci=i) for i, c in enumerate(cs) for s in c["series"]]


@check("C09-01")
def bar_data_title(orig, out):
    """图表数据值有改动（缓存的 c:val 变化），且图表标题文字有改动.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = charts(orig, orig.probe("C09-01")), charts(out, out.probe("C09-01"))
    if not b:
        return Result("未体现", f"导出里没有图表部件（原 {len(a)} 个），图表可能被转成图片或丢失")
    if len(a) != len(b):
        return Result("部分", f"图表数 {len(a)} → {len(b)}")
    data = [i for i, (x, y) in enumerate(zip(a, b)) if [s["vals"] for s in x["series"]] != [s["vals"] for s in y["series"]]]
    title = [i for i, (x, y) in enumerate(zip(a, b)) if x["title"].strip() != y["title"].strip()]
    note = f"数据变化的图表 {[i + 1 for i in data] or '无'}，标题变化的图表 {[i + 1 for i in title] or '无'}（只看缓存值，嵌入工作簿未核对）"
    if data and title:
        return Result("保留", note)
    return Result("部分" if data or title else "未体现", note)


def _series_pairs(a: list[dict], b: list[dict]) -> list[tuple[dict, dict]]:
    """Pair original and exported series by chart index and series name.

    @param a Original chart summaries.
    @param b Exported chart summaries.
    @returns (original series, exported series) pairs.
    """
    out = []
    for x, y in zip(a, b):
        for s in x["series"]:
            t = next((t for t in y["series"] if t["name"] == s["name"] and t["kind"] == s["kind"]), None)
            if t:
                out.append((s, t))
    return out


@check("C09-02")
def line_color_marker(orig, out):
    """某条折线系列的颜色改变，并且数据标记的形状、大小或与线不同的填充色改变.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = charts(orig, orig.probe("C09-02")), charts(out, out.probe("C09-02"))
    if not b:
        return Result("未体现", f"导出里没有图表部件（原 {len(a)} 个）")
    pairs = _series_pairs(a, b)
    lines = [(s, t) for s, t in pairs if s["kind"] == "lineChart"]
    color = [s["name"] for s, t in lines if t["color"] and t["color"] != s["color"]]
    marker = []
    for s, t in lines:
        if s["marker"] and t["marker"]:
            if s["marker"][:2] != t["marker"][:2] or (t["marker"][2] and t["marker"][2] != t["color"] and t["marker"][2] != s["marker"][2]):
                marker.append(s["name"])
    note = f"改色的折线 {color or '无'}，改标记的折线 {marker or '无'}"
    if color and marker:
        return Result("保留", note)
    return Result("部分" if color or marker else "未体现", note)


@check("C09-03")
def pie_value_label(orig, out):
    """饼图中某个扇区的值改变，并且数据标签的显示项（数值/百分比/类别名）或标签位置相对原图有变化.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = charts(orig, orig.probe("C09-03")), charts(out, out.probe("C09-03"))
    if not b:
        return Result("未体现", f"导出里没有图表部件（原 {len(a)} 个）")
    pairs = _series_pairs(a, b)
    data = [s["name"] for s, t in pairs if s["vals"] != t["vals"]]
    label_keys = ("showVal", "showPercent", "showCatName", "showSerName")
    lab = [s["name"] for s, t in pairs
           if any(t["labels"].get(k) for k in label_keys)
           and (any(bool(t["labels"].get(k)) != bool(s["labels"].get(k)) for k in label_keys)
                or t["labels"].get("points", 0) != s["labels"].get("points", 0)
                or (t["labels"].get("pos") and t["labels"].get("pos") != s["labels"].get("pos")))]
    note = f"值变化的系列 {data or '无'}，数据标签变化的系列 {lab or '无'}"
    if data and lab:
        return Result("保留", note)
    return Result("部分" if data or lab else "未体现", note)
