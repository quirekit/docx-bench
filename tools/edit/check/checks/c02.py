"""C02 段落格式."""
from ..docx import Docx, paragraphs, ppr, q, text, val
from ..registry import Result, check
from ._c01_04_lib import attr, eff_ppr, find_by_label, norm, pairs


def _sample_after(doc: Docx, probe_id: str, label: str):
    """名为 label 的说明行之后紧跟的示例段.

    @param doc 文档包。
    @param probe_id 探针 id。
    @param label 说明行开头（去空白）。
    @returns 示例段落，找不到时为 None。
    """
    pars = paragraphs(doc.probe(probe_id))
    head = find_by_label(pars, label)
    if head is None:
        return None
    i = next(i for i, p in enumerate(pars) if p is head)
    return pars[i + 1] if i + 1 < len(pars) else None


@check("C02-01")
def alignment(orig, out):
    """“居中”示例段应改为分散对齐（w:jc=distribute）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    par = _sample_after(out, "C02-01", "居中center")
    if par is None:
        return Result("无法判定", "找不到“居中”示例段")
    jc = val(eff_ppr(out, par, "w:jc"))
    if jc in ("distribute", "thaiDistribute"):
        return Result("保留", f"居中段的对齐为 {jc}")
    return Result("未体现", f"居中段的对齐为 {jc or '默认'}，不是分散对齐")


def _ind(doc: Docx, par) -> dict:
    """段落缩进各属性（左/右按 start/end 归一，单位为属性原值）.

    @param doc 文档包。
    @param par 段落。
    @returns 属性名到整数的字典。
    """
    el = eff_ppr(doc, par, "w:ind")
    out = {}
    for k, v in (el.attrib.items() if el is not None else []):
        name = k.split("}")[1].replace("start", "left").replace("end", "right")
        if v.lstrip("-").isdigit():
            out[name] = int(v)
    return out


@check("C02-02")
def indents(orig, out):
    """首行缩进段应改为悬挂缩进（hanging>0 且无首行缩进），且某段的左缩进有变化.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    samples = lambda d: [p for p in paragraphs(d.probe("C02-02"))[2:] if "排版引擎" in text(p)]
    so, sn = samples(orig), samples(out)
    if len(so) < 4 or len(sn) < 4:
        return Result("无法判定", "示例段数量不对")
    hang_new = [i for i in range(4) if (_ind(out, sn[i]).get("hanging", 0) > 0 or _ind(out, sn[i]).get("hangingChars", 0) > 0)
                and not (_ind(orig, so[i]).get("hanging", 0) or _ind(orig, so[i]).get("hangingChars", 0))]
    t = _ind(out, sn[1])
    first_to_hang = (t.get("hanging", 0) > 0 or t.get("hangingChars", 0) > 0) and not (t.get("firstLine", 0) > 0 or t.get("firstLineChars", 0) > 0)
    left_changed = []
    for i in range(4):
        a, b = _ind(orig, so[i]), _ind(out, sn[i])
        la = a.get("leftChars") if "leftChars" in a else a.get("left", 0)
        lb = b.get("leftChars") if "leftChars" in b else b.get("left", 0)
        same_kind = ("leftChars" in a) == ("leftChars" in b)
        if la != lb and (same_kind or abs((la or 0) - (lb or 0)) > 0):
            left_changed.append(i)
    note = f"首行缩进段{'已' if first_to_hang else '未'}改悬挂；左缩进有变化的示例段：{left_changed or '无'}"
    if first_to_hang and left_changed:
        return Result("保留", note)
    if first_to_hang or left_changed or hang_new:
        return Result("部分", note + (f"；悬挂缩进出现在别的段（第 {hang_new[0] + 1} 个示例）" if hang_new and not first_to_hang else ""))
    return Result("未体现", note)


@check("C02-03")
def line_spacing(orig, out):
    """“1.5 倍”示例段应为固定值 20 磅（exact 400），“最小值 20 磅”示例段应为 2 倍（auto 480）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    a, b = _sample_after(out, "C02-03", "1.5倍行距"), _sample_after(out, "C02-03", "最小值20磅")
    if a is None or b is None:
        return Result("无法判定", "找不到示例段")
    def spacing(par):
        el = eff_ppr(out, par, "w:spacing")
        return attr(el, "lineRule") or "auto", int(attr(el, "line") or 0)
    (ra, la), (rb, lb) = spacing(a), spacing(b)
    ok1 = ra == "exact" and abs(la - 400) <= 2
    ok2 = rb == "auto" and abs(lb - 480) <= 2
    note = f"原1.5倍行 {ra} {la}（要 exact 400），原最小值行 {rb} {lb}（要 auto 480）"
    return Result("保留" if ok1 and ok2 else "部分" if ok1 or ok2 else "未体现", note)


@check("C02-04")
def para_spacing(orig, out):
    """“段前 1 行、段后 0.5 行”段：段前应为 12 磅（before=240，无按行设置），段后应与原值不同.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    po, pn = find_by_label(paragraphs(orig.probe("C02-04")), "段前1行、段后0.5行"), find_by_label(paragraphs(out.probe("C02-04")), "段前1行、段后0.5行")
    if pn is None:
        return Result("无法判定", "找不到“段前 1 行、段后 0.5 行”段")
    so, sn = eff_ppr(orig, po, "w:spacing"), eff_ppr(out, pn, "w:spacing")
    before_ok = abs(int(attr(sn, "before") or 0) - 240) <= 2 and not int(attr(sn, "beforeLines") or 0)
    after_changed = (attr(sn, "after"), attr(sn, "afterLines")) != (attr(so, "after"), attr(so, "afterLines"))
    note = (f"段前 before={attr(sn, 'before')} beforeLines={attr(sn, 'beforeLines')}（要 240、无行单位）；"
            f"段后 after={attr(sn, 'after')} afterLines={attr(sn, 'afterLines')}（原 {attr(so, 'after')}/{attr(so, 'afterLines')}）")
    return Result("保留" if before_ok and after_changed else "部分" if before_ok or after_changed else "未体现", note)


def _tabs(doc: Docx, par) -> set:
    """段落的制表位集合（类型、位置、前导符），不含 clear.

    @param doc 文档包。
    @param par 段落。
    @returns 三元组集合。
    """
    el = eff_ppr(doc, par, "w:tabs")
    return {(attr(t, "val"), int(attr(t, "pos") or 0), attr(t, "leader") or "none")
            for t in (el if el is not None else []) if attr(t, "val") not in ("clear", None)}


@check("C02-05")
def tab_stops(orig, out):
    """应有段落新增带前导符的小数点对齐制表位，并有段落删除了原有制表位（同位置换类型不算）.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    added, removed = [], []
    for o, p in pairs(paragraphs(orig.probe("C02-05"))[2:], paragraphs(out.probe("C02-05"))[2:], 6):
        if p is None:
            continue
        to, tn = _tabs(orig, o), _tabs(out, p)
        new, gone = tn - to, to - tn
        converted = {x[1] for x in new} & {x[1] for x in gone}
        added += [x for x in new if x[1] not in converted or x[2] != "none"]
        removed += [x for x in gone if x[1] not in converted]
    dec = [x for x in added if x[0] == "decimal" and x[2] != "none"]
    note = f"新增制表位 {sorted(set(added))[:2] or '无'}；删除制表位 {sorted(set(removed))[:2] or '无'}"
    if dec and removed:
        return Result("保留", note)
    if added and removed:
        return Result("部分", note + "（新增的不是带前导符的小数点制表位）")
    if dec or removed or added:
        return Result("部分", note)
    return Result("未体现", note)


def _borders(doc: Docx, par) -> set:
    """段落四边边框的（线型, 颜色）集合，颜色 auto 与黑色等同.

    @param doc 文档包。
    @param par 段落。
    @returns 二元组集合。
    """
    el = eff_ppr(doc, par, "w:pBdr")
    out = set()
    for side in (el if el is not None else []):
        if side.tag.endswith(("}top", "}left", "}bottom", "}right")) and attr(side, "val") not in (None, "nil", "none"):
            color = (attr(side, "color") or "auto").upper()
            out.add((attr(side, "val"), "000000" if color == "AUTO" else color))
    return out


@check("C02-06")
def borders_shading(orig, out):
    """应有段落的边框线型改变、边框颜色改变，且底纹填充色改变.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    line = color = shade = False
    detail = []
    for o, p in pairs(paragraphs(orig.probe("C02-06"))[2:], paragraphs(out.probe("C02-06"))[2:], 6):
        if p is None:
            continue
        bo, bn = _borders(orig, o), _borders(out, p)
        if bn and bo:
            if {v for v, _ in bn} - {v for v, _ in bo}:
                line = True
            if {c for _, c in bn} - {c for _, c in bo}:
                color = True
        so, sn = eff_ppr(orig, o, "w:shd"), eff_ppr(out, p, "w:shd")
        if sn is not None and (attr(sn, "fill") or "auto").upper() != (attr(so, "fill") or "auto").upper() \
                and (attr(sn, "fill") or "auto").upper() not in ("AUTO",):
            shade = True
            detail.append(f"{norm(text(p))[:5]}底纹 {attr(so, 'fill')}→{attr(sn, 'fill')}")
    note = f"边框线型{'已' if line else '未'}改，颜色{'已' if color else '未'}改，底纹色{'已' if shade else '未'}改"
    n = line + color + shade
    return Result("保留" if n == 3 else "部分" if n else "未体现", note)


def _break_before(par) -> bool:
    """段落是否有段前分页（pageBreakBefore，或段首的分页符 run）.

    @param par 段落。
    @returns 是否段前分页。
    """
    pb = ppr(par, "w:pageBreakBefore")
    if pb is not None and val(pb) not in ("0", "false", "off"):
        return True
    for r in par.iter(q("w:r")):
        if text(r).strip():
            return False
        if any(b.get(q("w:type")) == "page" for b in r.findall(q("w:br"))):
            return True
    return False


def _flag(par, tag: str) -> bool:
    """开关类段落属性是否开启.

    @param par 段落。
    @param tag 如 ``w:keepNext``。
    @returns 是否开启。
    """
    el = ppr(par, tag)
    return el is not None and val(el) not in ("0", "false", "off")


@check("C02-07")
def pagination(orig, out):
    """“与下段同页”“段中不分页”的开关应有切换，并应有新的段落加了段前分页.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    po, pn = paragraphs(orig.probe("C02-07"))[1:], paragraphs(out.probe("C02-07"))[1:]
    kn = kl = pb = 0
    for o, p in pairs(po, pn, 8):
        if p is None:
            continue
        kn += _flag(o, "w:keepNext") != _flag(p, "w:keepNext")
        kl += _flag(o, "w:keepLines") != _flag(p, "w:keepLines")
        pb += _break_before(p) and not _break_before(o)
    note = f"与下段同页切换 {kn} 处，段中不分页切换 {kl} 处，新增段前分页 {pb} 处"
    n = bool(kn) + bool(kl) + bool(pb)
    return Result("保留" if n == 3 else "部分" if n else "未体现", note)


@check("C02-09")
def chinese_layout(orig, out):
    """标点挤压（文档 characterSpacingControl 改变，或段落新开 topLinePunct）与中西文自动加空（autoSpaceDE/DN 有切换）都应体现.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    def csc(doc):
        el = doc.xml("word/settings.xml")
        el = el.find(q("w:characterSpacingControl")) if el is not None else None
        return val(el)
    punct = csc(orig) != csc(out) and csc(out) is not None
    space = space_on = squeeze = 0
    for o, p in pairs(paragraphs(orig.probe("C02-09")), paragraphs(out.probe("C02-09")), 8):
        if p is None:
            continue
        for tag in ("w:autoSpaceDE", "w:autoSpaceDN"):
            on_o = ppr(o, tag) is None or val(ppr(o, tag)) not in ("0", "false")
            on_p = ppr(p, tag) is None or val(ppr(p, tag)) not in ("0", "false")
            space += on_o and not on_p
            space_on += on_p and not on_o and ppr(p, tag) is None
            space += on_p and not on_o and ppr(p, tag) is not None
        squeeze += _flag(p, "w:topLinePunct") and not _flag(o, "w:topLinePunct")
    punct = punct or bool(squeeze)
    note = (f"标点挤压{'已' if punct else '未'}变（characterSpacingControl {csc(orig)}→{csc(out)}，段落 topLinePunct 新增 {squeeze}）；"
            f"中西文自动加空有切换 {space} 处（关→开仅在显式写出属性时计）" + (f"（另有 {space_on} 处关→开但属性被省略，可能是导出丢了属性，不计）" if space_on else ""))
    return Result("保留" if punct and space else "部分" if punct or space else "未体现", note)


def _outline_level(doc: Docx, par) -> int | None:
    """段落生效的大纲级别（直接、样式链；标题样式按名称推）.

    @param doc 文档包。
    @param par 段落。
    @returns 0 起的级别，没有则 None。
    """
    import re
    from ._c01_04_lib import par_style_id, style_chain
    lv = eff_ppr(doc, par, "w:outlineLvl")
    if lv is not None:
        return int(val(lv))
    for s in style_chain(doc, par_style_id(doc, par)):
        m = re.fullmatch(r"(?:heading|标题)\s*(\d)", (val(s.find(q("w:name"))) or "").lower())
        if m:
            return int(m.group(1)) - 1
    return None


@check("C02-10")
def outline_level(orig, out):
    """原为大纲 2 级的段落应有一个变为大纲 1 级（直接设置或套用标题 1），导航窗格变化只能据此推断.

    @param orig Original probe document.
    @param out Product export.
    @returns Check result.
    """
    changed = []
    for o, p in pairs(paragraphs(orig.probe("C02-10"))[2:], paragraphs(out.probe("C02-10"))[2:], 6):
        if p is not None and _outline_level(orig, o) == 1 and _outline_level(out, p) == 0:
            changed.append(norm(text(p))[:8])
    if changed:
        return Result("保留", f"“{changed[0]}”的大纲级别由 2 级变为 1 级（导航窗格实际显示需另看界面）")
    now = [_outline_level(out, p) for o, p in pairs(paragraphs(orig.probe("C02-10"))[2:], paragraphs(out.probe("C02-10"))[2:], 6) if p is not None and _outline_level(orig, o) == 1]
    return Result("未体现", f"原 2 级段落的大纲级别仍为 {now}")
