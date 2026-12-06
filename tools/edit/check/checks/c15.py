"""C15 控件与对象."""
from ..docx import q, text
from ..registry import Result, check

W14 = "http://schemas.microsoft.com/office/word/2010/wordml"


def _controls(els):
    """Content controls of a slice grouped by type.

    @param els Probe slice.
    @returns Dict type → list of (text, extra) where extra is the date or the checked flag.
    """
    out = {"text": [], "dropDownList": [], "comboBox": [], "date": [], "checkbox": []}
    for el in els:
        for s in el.iter(q("w:sdt")):
            pr = s.find(q("w:sdtPr"))
            content = s.find(q("w:sdtContent"))
            if pr is None or content is None:
                continue
            for ch in pr:
                n = ch.tag.split("}")[1]
                if n in out:
                    extra = None
                    if n == "date":
                        extra = ch.get(q("w:fullDate"))
                    if n == "checkbox":
                        ck = next((x for x in ch.iter() if x.tag == f"{{{W14}}}checked"), None)
                        extra = ck.get(f"{{{W14}}}val") if ck is not None else None
                    out[n].append(("".join(text(content).split()), extra))
    return out


@check("C15-01")
def content_controls(orig, out):
    """四项操作各自体现在对应控件里：纯文本控件文字改变、下拉项改变、日期改变、复选框由未选变已选.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = _controls(orig.probe("C15-01")), _controls(out.probe("C15-01"))
    done, lost = [], []
    if not any(b.values()):
        return Result("未体现", "导出里没有任何内容控件（w:sdt），控件被改写成普通文字")
    def changed(kind, pred):
        if not b[kind] and a[kind]:
            lost.append(kind)
            return False
        return any(pred(x, y) for x, y in zip(a[kind], b[kind]))
    if changed("text", lambda x, y: x[0] != y[0]):
        done.append("文字")
    if changed("dropDownList", lambda x, y: x[0] != y[0]) or changed("comboBox", lambda x, y: x[0] != y[0] and "手工" not in y[0]):
        done.append("下拉项")
    if changed("date", lambda x, y: x[1] != y[1] or x[0] != y[0]):
        done.append("日期")
    ca, cb = a["checkbox"], b["checkbox"]
    if not cb and ca:
        lost.append("checkbox")
    elif any(x[1] in ("0", None) and (y[1] == "1" or y[0] == "☒") and x[0] != y[0] for x, y in zip(ca, cb)):
        if any(y[1] == "1" and not y[0] for _, y in zip(ca, cb)):
            lost.append("checkbox 内容为空")
        else:
            done.append("复选框")
    names = {"text": "纯文本", "dropDownList": "下拉列表", "comboBox": "组合框", "date": "日期", "checkbox": "复选框"}
    note = f"已体现 {len(done)}/4：{'、'.join(done) or '无'}" + (f"；导出缺陷：{'、'.join(names.get(k, k) for k in lost)}" if lost else "")
    if len(done) == 4:
        return Result("保留", note)
    return Result("部分" if done else "未体现", note)
