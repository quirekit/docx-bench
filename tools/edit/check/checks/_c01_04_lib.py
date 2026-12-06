"""C01-C04 检查共用的本地 helper：有效属性解析与按文本配对段落."""
from __future__ import annotations

import re

from ..docx import Docx, ppr, q, text, val


def norm(t: str) -> str:
    """去掉所有空白，便于比较段落文本.

    @param t 原文本。
    @returns 去空白后的文本。
    """
    return re.sub(r"\s+", "", t)


def style_chain(doc: Docx, style_id: str | None) -> list:
    """沿 basedOn 取样式链，自身在前.

    @param doc 文档包。
    @param style_id 起始样式 id。
    @returns w:style 元素列表。
    """
    out, seen = [], set()
    while style_id and style_id not in seen:
        seen.add(style_id)
        s = doc.style(style_id)
        if s is None:
            break
        out.append(s)
        style_id = val(s.find(q("w:basedOn")))
    return out


def default_style(doc: Docx, kind: str = "paragraph") -> str | None:
    """默认段落（或字符）样式 id.

    @param doc 文档包。
    @param kind 样式类型。
    @returns 样式 id，没有则 None。
    """
    root = doc.xml("word/styles.xml")
    for s in root.findall(q("w:style")) if root is not None else []:
        if s.get(q("w:type")) == kind and s.get(q("w:default")) in ("1", "true"):
            return s.get(q("w:styleId"))
    return None


def par_style_id(doc: Docx, par) -> str | None:
    """段落生效的样式 id（未指定则为默认段落样式）.

    @param doc 文档包。
    @param par 段落。
    @returns 样式 id。
    """
    return val(ppr(par, "w:pStyle")) or default_style(doc)


def rpr_levels(doc: Docx, par, run) -> list:
    """run 属性各层 rPr，优先级由高到低：直接格式、字符样式链、段落样式链、文档默认.

    @param doc 文档包。
    @param par run 所在段落。
    @param run 运行。
    @returns w:rPr 元素列表。
    """
    out = [run.find(q("w:rPr"))]
    rs = run.find(f"{q('w:rPr')}/{q('w:rStyle')}")
    for s in style_chain(doc, val(rs)) + style_chain(doc, par_style_id(doc, par)):
        out.append(s.find(q("w:rPr")))
    root = doc.xml("word/styles.xml")
    if root is not None:
        out.append(root.find(f"{q('w:docDefaults')}/{q('w:rPrDefault')}/{q('w:rPr')}"))
    return [x for x in out if x is not None]


def eff_rpr(doc: Docx, par, run, tag: str):
    """某个 run 属性的生效元素：直接格式 > 字符样式 > 段落样式链 > 文档默认.

    @param doc 文档包。
    @param par run 所在段落。
    @param run 运行。
    @param tag 如 ``w:sz``。
    @returns 属性元素，没有则 None。
    """
    for lv in rpr_levels(doc, par, run):
        el = lv.find(q(tag))
        if el is not None:
            return el
    return None


def eff_rattr(doc: Docx, par, run, tag: str, name: str) -> str | None:
    """run 属性元素上某个属性的生效值（逐层找第一个带该属性的）.

    @param doc 文档包。
    @param par run 所在段落。
    @param run 运行。
    @param tag 属性元素，如 ``w:rFonts``。
    @param name 属性名，如 ``eastAsia``。
    @returns 属性值，没有则 None。
    """
    for lv in rpr_levels(doc, par, run):
        el = lv.find(q(tag))
        if el is not None and el.get(q(f"w:{name}")) is not None:
            return el.get(q(f"w:{name}"))
    return None


def eff_ppr(doc: Docx, par, tag: str):
    """某个段落属性的生效元素：直接格式 > 段落样式链 > 文档默认.

    @param doc 文档包。
    @param par 段落。
    @param tag 如 ``w:spacing``。
    @returns 属性元素，没有则 None。
    """
    el = ppr(par, tag)
    if el is not None:
        return el
    for s in style_chain(doc, par_style_id(doc, par)):
        el = s.find(f"{q('w:pPr')}/{q(tag)}")
        if el is not None:
            return el
    root = doc.xml("word/styles.xml")
    return root.find(f"{q('w:docDefaults')}/{q('w:pPrDefault')}/{q('w:pPr')}/{q(tag)}") if root is not None else None


def attr(el, name: str) -> str | None:
    """读 w: 命名空间属性.

    @param el 元素或 None。
    @param name 属性名，如 ``line``。
    @returns 值或 None。
    """
    return None if el is None else el.get(q(f"w:{name}"))


def on(el) -> bool:
    """开关类属性（w:b 等）是否开启；元素缺失为关.

    @param el 属性元素或 None。
    @returns 是否开启。
    """
    return el is not None and val(el) not in ("0", "false", "off")


def pairs(orig_pars: list, out_pars: list, n: int = 8) -> list[tuple]:
    """按段落开头文字把原文段落与导出段落配对.

    @param orig_pars 原文段落。
    @param out_pars 导出段落。
    @param n 比较的前缀字数。
    @returns (原段落, 导出段落或 None) 列表。
    """
    used, res = set(), []
    for o in orig_pars:
        k = norm(text(o))[:n]
        hit = next((i for i, p in enumerate(out_pars) if i not in used and k and norm(text(p))[:n] == k), None)
        if hit is not None:
            used.add(hit)
        res.append((o, None if hit is None else out_pars[hit]))
    return res


def text_runs(par) -> list:
    """段落内带文字的 run.

    @param par 段落。
    @returns run 列表。
    """
    return [r for r in par.iter(q("w:r")) if text(r).strip()]


def body_runs(par, sep: str = "：") -> list:
    """段落中分隔符之后的 run（探针示例文字，不含“标签：”部分）；run 跨过分隔符也算.

    @param par 段落。
    @param sep 标签与示例的分隔符。
    @returns run 列表；没有分隔符时返回全部文字 run。
    """
    full = text(par)
    cut = full.find(sep)
    pos, out = 0, []
    for r in par.iter(q("w:r")):
        t = text(r)
        if not t:
            continue
        end = pos + len(t)
        if cut < 0 or end > cut + 1:
            out.append(r)
        pos = end
    return out


def find_by_label(pars: list, label: str):
    """按去空白后的开头文字找段落.

    @param pars 段落列表。
    @param label 开头文字（去空白）。
    @returns 段落或 None。
    """
    return next((p for p in pars if norm(text(p)).startswith(label)), None)


def chars_with_runs(par, after: str = "：") -> list[tuple[str, object]]:
    """段落分隔符之后的每个字符及其所在 run.

    @param par 段落。
    @param after 分隔符，取第一个之后的字符。
    @returns (字符, run) 列表。
    """
    items = [(c, r) for r in par.iter(q("w:r")) for c in text(r)]
    cut = "".join(c for c, _ in items).find(after)
    return items[cut + 1:] if cut >= 0 else items


def num_of(doc: Docx, par) -> tuple[str | None, int | None]:
    """段落生效的编号（numId, ilvl）：直接格式优先，其次段落样式链.

    @param doc 文档包。
    @param par 段落。
    @returns (numId, ilvl)；没有编号则 (None, None)。
    """
    pr = par.find(f"{q('w:pPr')}/{q('w:numPr')}")
    levels = [pr] if pr is not None else []
    levels += [s.find(f"{q('w:pPr')}/{q('w:numPr')}") for s in style_chain(doc, par_style_id(doc, par))]
    num = lvl = None
    for pr in levels:
        if pr is None:
            continue
        if num is None and pr.find(q("w:numId")) is not None:
            num = val(pr.find(q("w:numId")))
        if lvl is None and pr.find(q("w:ilvl")) is not None:
            lvl = int(val(pr.find(q("w:ilvl"))) or 0)
    if num in (None, "0"):
        return None, None
    return num, lvl or 0


def num_level(doc: Docx, num_id: str | None, ilvl: int | None) -> dict:
    """某编号层级的定义（含 lvlOverride）：start、numFmt、lvlText、isLgl、pStyle、suff、符号字体.

    @param doc 文档包。
    @param num_id numId。
    @param ilvl 层级。
    @returns 字典；找不到时为空字典。
    """
    root = doc.xml("word/numbering.xml")
    if root is None or num_id is None:
        return {}
    num = next((n for n in root.findall(q("w:num")) if n.get(q("w:numId")) == num_id), None)
    if num is None:
        return {}
    abs_id = val(num.find(q("w:abstractNumId")))
    absn = next((a for a in root.findall(q("w:abstractNum")) if a.get(q("w:abstractNumId")) == abs_id), None)
    lvl = next((x for x in absn.findall(q("w:lvl")) if x.get(q("w:ilvl")) == str(ilvl)), None) if absn is not None else None
    out: dict = {}
    for ov in num.findall(q("w:lvlOverride")):
        if ov.get(q("w:ilvl")) == str(ilvl):
            so = ov.find(q("w:startOverride"))
            if so is not None:
                out["startOverride"] = val(so)
            if ov.find(q("w:lvl")) is not None:
                lvl = ov.find(q("w:lvl"))
    if lvl is not None:
        out.update(start=val(lvl.find(q("w:start"))), fmt=val(lvl.find(q("w:numFmt"))),
                   text=val(lvl.find(q("w:lvlText"))), legal=lvl.find(q("w:isLgl")) is not None,
                   pstyle=val(lvl.find(q("w:pStyle"))), suff=val(lvl.find(q("w:suff"))),
                   font=attr(lvl.find(f"{q('w:rPr')}/{q('w:rFonts')}"), "ascii"),
                   picbullet=lvl.find(q("w:lvlPicBulletId")) is not None, abstract=abs_id)
    return out
