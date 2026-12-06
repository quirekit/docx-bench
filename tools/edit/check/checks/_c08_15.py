"""Local helpers shared by the C08-C15 edit checks."""
from __future__ import annotations

import hashlib
import io

from ..docx import Docx, paragraphs, q, text, val


def pictures(d: Docx, els: list) -> list[dict]:
    """Drawings in a probe slice with geometry and picture content.

    @param d Package.
    @param els Probe slice.
    @returns One dict per w:drawing: kind (inline/anchor), cx, cy, posH, posV, wrap, color (mean RGB or None), hash.
    """
    rel = d.rels()
    out = []
    for el in els:
        for g in el.iter(q("w:drawing")):
            k = g[0]
            ex = k.find(q("wp:extent"))
            info = {"kind": k.tag.split("}")[1], "cx": int(ex.get("cx")) if ex is not None else 0,
                    "cy": int(ex.get("cy")) if ex is not None else 0, "wrap": None, "color": None, "hash": None,
                    "posH": None, "posV": None, "el": k}
            for key, tag in (("posH", "wp:positionH"), ("posV", "wp:positionV")):
                e = k.find(q(tag))
                if e is not None:
                    info[key] = (e.get("relativeFrom"), "".join(e.itertext()).strip(), (e[0].tag.split("}")[1] if len(e) else ""))
            for w in k:
                n = w.tag.split("}")[1]
                if n.startswith("wrap") and n != "wrapPolygon":
                    info["wrap"] = n
            blip = next(iter(k.iter(q("a:blip"))), None)
            if blip is not None:
                tgt = rel.get(blip.get(q("r:embed")))
                if tgt and tgt[0] in d.parts:
                    raw = d.parts[tgt[0]]
                    info["hash"] = hashlib.md5(raw).hexdigest()
                    info["color"] = mean_color(raw)
            out.append(info)
    return out


def mean_color(raw: bytes):
    """Mean RGB of an image.

    @param raw Image bytes.
    @returns (r, g, b), or None when the format cannot be decoded.
    """
    try:
        from PIL import Image
        return Image.open(io.BytesIO(raw)).convert("RGB").resize((1, 1)).getpixel((0, 0))
    except Exception:
        return None


def same_image(a: dict, b: dict) -> bool:
    """Whether two pictures show the same image (mean colour, else hash).

    @param a First picture dict.
    @param b Second picture dict.
    @returns True when they match.
    """
    if a["color"] and b["color"]:
        return max(abs(x - y) for x, y in zip(a["color"], b["color"])) < 25
    return a["hash"] == b["hash"]


def tracked(els: list, tag: str) -> list:
    """Tracked-change elements of one kind in a slice.

    @param els Probe slice.
    @param tag Prefixed tag such as ``w:ins``.
    @returns Elements that are not paragraph-mark markers (not inside w:rPr).
    """
    out = []
    for el in els:
        for e in el.iter(q(tag)):
            if e.getparent().tag != q("w:rPr") and e.getparent().tag != q("w:trPr"):
                out.append(e)
    return out


def plain_text(els: list) -> str:
    """Text outside tracked insertions and deletions.

    @param els Probe slice.
    @returns Concatenated untracked text.
    """
    out = []
    for p in paragraphs(els):
        for r in p.iter(q("w:r")):
            anc = {a.tag for a in r.iterancestors()}
            if q("w:ins") in anc or q("w:del") in anc:
                continue
            out.append(text(r))
    return "".join(out)


def tracked_text(els: list, tag: str) -> str:
    """Text inside tracked insertions or deletions, deleted text included for w:del.

    @param els Probe slice.
    @param tag ``w:ins`` or ``w:del``.
    @returns Concatenated text.
    """
    out = []
    for e in tracked(els, tag):
        for n in e.iter(q("w:t"), q("w:delText")):
            out.append(n.text or "")
    return "".join(out)


def all_text(els: list) -> str:
    """All text of a slice, deleted text excluded.

    @param els Probe slice.
    @returns Text.
    """
    return "".join(text(e) for e in els)


MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
NAMED = {"red": "ff0000", "green": "008000", "blue": "0000ff", "yellow": "ffff00", "purple": "800080", "black": "000000",
         "white": "ffffff", "orange": "ffa500", "gray": "808080", "grey": "808080", "lime": "00ff00", "teal": "008080"}
VML_PRST = {"rect": "rect", "roundrect": "roundRect", "oval": "ellipse", "line": "line", "shape": "shape"}


def _hex(c: str | None) -> str | None:
    """Normalise a colour to lower-case hex without ``#``.

    @param c Colour text such as ``#DEEBF7``, ``purple`` or ``FF0000``.
    @returns Six hex digits, or None when empty or unknown.
    """
    if not c:
        return None
    c = c.strip().lower().lstrip("#").split(" ")[0]
    c = NAMED.get(c, c)
    return c if len(c) == 6 and all(ch in "0123456789abcdef" for ch in c) else None


def _pt(s: str | None) -> float | None:
    """Parse a VML length in points.

    @param s Text like ``1.5pt``.
    @returns Points, or None.
    """
    if s and s.endswith("pt"):
        try:
            return float(s[:-2])
        except ValueError:
            return None
    return None


def shapes(els: list) -> list[dict]:
    """Drawing shapes and VML shapes of a slice in document order (fallback copies skipped).

    @param els Probe slice.
    @returns Dicts: prst, fill (hex, 'none', 'grad' or None), line (hex, 'none' or None), width (points or None),
        dash (str or None), text, pos (style/position text), size (cx, cy in EMU or None), el.
    """
    out = []
    for el in els:
        for e in el.iter(q("wps:wsp"), q("v:rect"), q("v:roundrect"), q("v:oval"), q("v:shape"), q("v:line")):
            if any(a.tag == f"{{{MC}}}Fallback" for a in e.iterancestors()):
                continue
            im = e.find(q("v:imagedata"))
            if e.tag == q("v:shape") and im is not None and (im.get(q("r:id")) or im.get(q("r:pict"))):
                continue
            txt = "".join(text(p) for p in e.iter(q("w:p")))
            d = {"el": e, "text": txt, "dash": None, "width": None, "fill": None, "line": None, "pos": "", "size": None}
            if e.tag == q("wps:wsp"):
                sp = e.find(q("wps:spPr"))
                pg = sp.find(q("a:prstGeom")) if sp is not None else None
                d["prst"] = pg.get("prst") if pg is not None else "custom"
                if sp is not None:
                    d["fill"] = _fill(sp)
                    ln = sp.find(q("a:ln"))
                    if ln is not None:
                        if ln.find(q("a:noFill")) is not None:
                            d["line"] = "none"
                        else:
                            c = ln.find(f"{q('a:solidFill')}/{q('a:srgbClr')}")
                            d["line"] = _hex(c.get("val")) if c is not None else None
                        if ln.get("w"):
                            d["width"] = int(ln.get("w")) / 12700
                        pd = ln.find(q("a:prstDash"))
                        d["dash"] = pd.get("val") if pd is not None and pd.get("val") != "solid" else None
                    ext = sp.find(f"{q('a:xfrm')}/{q('a:ext')}")
                    if ext is not None:
                        d["size"] = (int(ext.get("cx")), int(ext.get("cy")))
            else:
                d["prst"] = VML_PRST[e.tag.split("}")[1]]
                f = e.find(q("v:fill"))
                if e.get("filled") == "f":
                    d["fill"] = "none"
                elif f is not None and f.get("type") in ("gradient", "gradientRadial", "pattern", "tile"):
                    d["fill"] = "grad"
                else:
                    d["fill"] = _hex(e.get("fillcolor"))
                st = e.find(q("v:stroke"))
                d["line"] = "none" if e.get("stroked") == "f" else _hex(e.get("strokecolor") or (st.get("color") if st is not None else None))
                d["width"] = _pt(e.get("strokeweight") or (st.get("weight") if st is not None else None))
                if st is not None and st.get("dashstyle") not in (None, "solid"):
                    d["dash"] = st.get("dashstyle")
                d["pos"] = e.get("style") or ""
            out.append(d)
    return out


def _fill(sp) -> str | None:
    """Fill of a DrawingML shape properties element.

    @param sp wps:spPr element.
    @returns Hex colour, 'none', 'grad' or None.
    """
    if sp.find(q("a:noFill")) is not None:
        return "none"
    if sp.find(q("a:gradFill")) is not None or sp.find(q("a:pattFill")) is not None or sp.find(q("a:blipFill")) is not None:
        return "grad"
    c = sp.find(f"{q('a:solidFill')}/{q('a:srgbClr')}")
    return _hex(c.get("val")) if c is not None else None


def pair_shapes(a: list[dict], b: list[dict]) -> list[tuple[dict, dict | None]]:
    """Match original shapes with exported ones by position, else by geometry and text.

    @param a Original shapes.
    @param b Exported shapes.
    @returns (original, exported or None) pairs.
    """
    if len(a) == len(b):
        return list(zip(a, b))
    left, out = list(b), []
    for x in a:
        m = next((y for y in left if y["prst"] == x["prst"] and y["text"][:6] == x["text"][:6]), None) \
            or next((y for y in left if y["prst"] == x["prst"]), None)
        if m is not None:
            left.remove(m)
        out.append((x, m))
    return out


def fill_changed(x: dict, y: dict) -> bool:
    """Whether a solid fill was recoloured (gradient or no-fill conversions are not counted as edits).

    @param x Original shape.
    @param y Exported shape.
    @returns True when both fills are solid colours and differ.
    """
    solid = lambda v: v not in (None, "none", "grad")
    return solid(x["fill"]) and solid(y["fill"]) and x["fill"] != y["fill"]


def line_changed(x: dict, y: dict) -> bool:
    """Whether the outline was edited: recoloured, a dash added, or a visibly different weight (>= 1 pt).

    Dashes dropped or the 0.75 pt default width are treated as export side effects, not edits.

    @param x Original shape.
    @param y Exported shape.
    @returns True when the outline differs by an edit.
    """
    solid = lambda v: v not in (None, "none")
    if solid(x["line"]) and solid(y["line"]) and x["line"] != y["line"]:
        return True
    if y["dash"] and y["dash"] != x["dash"]:
        return True
    return (x["width"] is not None and y["width"] is not None and y["line"] != "none"
            and abs(x["width"] - y["width"]) > 0.15 and y["width"] >= 1.0)


def text_added(x: dict, y: dict) -> bool:
    """Whether the shape gained or changed text (longer than before, or newly non-empty).

    @param x Original shape.
    @param y Exported shape.
    @returns True when the text was extended or replaced.
    """
    a, b = "".join(x["text"].split()), "".join(y["text"].split())
    return a != b and len(b) >= len(a)


def vml_position(style: str) -> dict:
    """Position tokens of a VML style string.

    @param style The style attribute.
    @returns Values of left, top, margin-left, margin-top and the mso-position keys that appear.
    """
    keys = ("left", "top", "margin-left", "margin-top", "mso-position-horizontal", "mso-position-vertical")
    out = {}
    for part in style.split(";"):
        k, _, v = part.partition(":")
        if k.strip() in keys:
            out[k.strip()] = v.strip()
    return out


def charts(d: Docx, els: list) -> list[dict]:
    """Charts referenced in a probe slice, summarised.

    @param d Package.
    @param els Probe slice.
    @returns One dict per chart: title, kinds, series (name, cats, vals, color, marker, labels, points), part.
    """
    rel = d.rels()
    out = []
    for el in els:
        for ch in el.iter(q("c:chart")):
            tgt = rel.get(ch.get(q("r:id")))
            root = d.xml(tgt[0]) if tgt else None
            if root is None:
                continue
            out.append(chart_summary(root, tgt[0]))
    return out


def _color(sp) -> str | None:
    """Colour of a series or point shape properties.

    @param sp c:spPr element or None.
    @returns Hex or scheme colour name, None when absent.
    """
    if sp is None:
        return None
    c = sp.find(f"{q('a:solidFill')}/*")
    if c is None:
        c = sp.find(f"{q('a:ln')}/{q('a:solidFill')}/*")
    if c is None:
        return None
    return (c.get("val") or "").lower()


def chart_summary(root, part: str = "") -> dict:
    """Summarise one chart part.

    @param root c:chartSpace root.
    @param part Part name.
    @returns Dict with title, kinds and series details.
    """
    t = root.find(f".//{q('c:chart')}/{q('c:title')}")
    title = "".join(x.text or "" for x in t.iter(q("a:t"))) if t is not None else ""
    plot = root.find(f".//{q('c:plotArea')}")
    kinds, series = [], []
    for grp in plot if plot is not None else []:
        n = grp.tag.split("}")[1]
        if not n.endswith("Chart"):
            continue
        kinds.append(n)
        for s in grp.findall(q("c:ser")):
            nm = s.find(f"{q('c:tx')}//{q('c:v')}")
            cats = [v.text for v in s.findall(f"{q('c:cat')}//{q('c:pt')}/{q('c:v')}")]
            vals = [v.text for v in s.findall(f"{q('c:val')}//{q('c:pt')}/{q('c:v')}")]
            mk = s.find(q("c:marker"))
            lb = s.find(q("c:dLbls"))
            labels = {}
            if lb is not None:
                for tag in ("showVal", "showPercent", "showCatName", "showSerName"):
                    e = lb.find(q(f"c:{tag}"))
                    labels[tag] = e is not None and e.get("val") in (None, "1", "true")
                labels["points"] = len(lb.findall(q("c:dLbl")))
                labels["pos"] = _att(lb.find(q("c:dLblPos")))
            pts = {}
            for dp in s.findall(q("c:dPt")):
                pts[dp.find(q("c:idx")).get("val")] = _color(dp.find(q("c:spPr")))
            series.append({
                "kind": n, "name": nm.text if nm is not None else None, "cats": cats, "vals": vals,
                "color": _color(s.find(q("c:spPr"))),
                "marker": (_att(mk.find(q("c:symbol"))), _att(mk.find(q("c:size"))), _color(mk.find(q("c:spPr")))) if mk is not None else None,
                "labels": labels, "points": pts,
            })
    return {"title": title, "kinds": kinds, "series": series, "part": part}


def _att(el) -> str | None:
    """Plain ``val`` attribute of a chart element.

    @param el Element or None.
    @returns The value, or None.
    """
    return None if el is None else el.get("val")


def fields(el) -> list[dict]:
    """Fields under an element (complex and simple), in document order.

    @param el Paragraph or container.
    @returns Dicts with instr (str), result (str), par (enclosing w:p).
    """
    out, stack = [], []
    for e in el.iter(q("w:fldChar"), q("w:instrText"), q("w:t"), q("w:fldSimple")):
        if e.tag == q("w:fldSimple"):
            out.append({"instr": (e.get(q("w:instr")) or "").strip(), "result": text(e), "par": next(e.iterancestors(q("w:p")), None)})
        elif e.tag == q("w:fldChar"):
            t = val(e, "w:fldCharType")
            if t == "begin":
                f = {"instr": "", "result": "", "sep": False, "par": next(e.iterancestors(q("w:p")), None)}
                stack.append(f)
                out.append(f)
            elif t == "separate" and stack:
                stack[-1]["sep"] = True
            elif t == "end" and stack:
                stack.pop()
        elif e.tag == q("w:instrText") and stack:
            stack[-1]["instr"] += e.text or ""
        elif e.tag == q("w:t"):
            for f in stack:
                if f["sep"]:
                    f["result"] += e.text or ""
    for f in out:
        f["instr"] = f["instr"].strip()
    return out


def slice_fields(els: list) -> list[dict]:
    """Fields of a whole probe slice.

    @param els Probe slice.
    @returns Field dicts.
    """
    out = []
    for el in els:
        out.extend(fields(el))
    return out


def bookmark_paragraphs(d: Docx) -> dict[str, str]:
    """Text of the paragraph that holds each bookmark start, over the whole body.

    @param d Package.
    @returns Paragraph text by bookmark name.
    """
    out = {}
    for b in d.body.iter(q("w:bookmarkStart")):
        p = next(b.iterancestors(q("w:p")), None)
        if p is not None and b.get(q("w:name")):
            out[b.get(q("w:name"))] = text(p)
    return out


def style_name(d: Docx, par) -> str:
    """Lower-case display name of a paragraph's style.

    @param d Package.
    @param par Paragraph.
    @returns Style name, or empty.
    """
    sid = val(par.find(f"{q('w:pPr')}/{q('w:pStyle')}"))
    st = d.style(sid) if sid else None
    return (val(st.find(q("w:name"))) or "").lower() if st is not None else (sid or "").lower()


def headings(d: Docx, els: list) -> list[str]:
    """Texts of heading paragraphs in a slice.

    @param d Package.
    @param els Probe slice.
    @returns Heading texts in order.
    """
    out = []
    for p in paragraphs(els):
        n = style_name(d, p)
        if n.startswith("heading") or n in ("1", "2", "3", "4"):
            out.append(text(p).strip())
    return out


REVISION_TAGS = ("w:ins", "w:del", "w:rPrChange", "w:pPrChange", "w:moveFrom", "w:moveTo", "w:sectPrChange", "w:tblPrChange", "w:trPrChange", "w:tcPrChange")


def revisions(els: list) -> list:
    """Tracked-change elements in a slice, paragraph-mark markers included.

    @param els Probe slice.
    @returns Revision elements.
    """
    out = []
    for el in els:
        for e in el.iter(*[q(t) for t in REVISION_TAGS]):
            out.append(e)
    return out


W15 = "http://schemas.microsoft.com/office/word/2012/wordml"
W14 = "http://schemas.microsoft.com/office/word/2010/wordml"


def comments(d: Docx) -> list[dict]:
    """Comments of a package with thread parent and resolved state.

    @param d Package.
    @returns Dicts: id, author, text, key (author+text prefix), parent (key or None), done (bool).
    """
    root = d.xml("word/comments.xml")
    ext = d.xml("word/commentsExtended.xml")
    info = {}
    for e in ext if ext is not None else []:
        info[e.get(f"{{{W15}}}paraId")] = (e.get(f"{{{W15}}}paraIdParent"), e.get(f"{{{W15}}}done") in ("1", "true"))
    items = []
    for c in root if root is not None else []:
        pids = [p.get(f"{{{W14}}}paraId") for p in c.iter(q("w:p"))]
        t = "".join(text(c).split())
        items.append({"id": c.get(q("w:id")), "author": c.get(q("w:author")), "text": t, "key": t[:14], "pids": pids})
    by_pid = {p: it for it in items for p in it["pids"] if p}
    for it in items:
        parent, done = None, False
        for p in it["pids"]:
            if p in info:
                pp, dn = info[p]
                parent = parent or pp
                done = done or dn
        it["parent"] = by_pid[parent]["key"] if parent in by_pid else None
        it["done"] = done
    return items


def linear(el) -> str:
    """Linear text of a math element that keeps the structure (fractions, radicals, scripts, n-ary, matrices).

    @param el An OMML element.
    @returns A compact string, equal for equal formulas.
    """
    n = el.tag.split("}")[1]
    kid = lambda t: next((c for c in el if c.tag == q(f"m:{t}")), None)
    sub = lambda t: linear(kid(t)) if kid(t) is not None else ""
    if n == "t":
        return el.text or ""
    if n == "f":
        return f"({sub('num')})/({sub('den')})"
    if n == "rad":
        return f"rad[{sub('deg')}]({sub('e')})"
    if n == "sSub":
        return f"{sub('e')}_{{{sub('sub')}}}"
    if n == "sSup":
        return f"{sub('e')}^{{{sub('sup')}}}"
    if n == "sSubSup":
        return f"{sub('e')}_{{{sub('sub')}}}^{{{sub('sup')}}}"
    if n == "nary":
        pr = kid("naryPr")
        ch = pr.find(q("m:chr")).get(q("m:val")) if pr is not None and pr.find(q("m:chr")) is not None else "∫"
        return f"nary{ch}[{sub('sub')}..{sub('sup')}]({sub('e')})"
    if n in ("limLow", "limUpp"):
        return f"{n}({sub('e')};{sub('lim')})"
    if n == "m":
        return "mat[" + ";".join(",".join(linear(c) for c in r.findall(q("m:e"))) for r in el.findall(q("m:mr"))) + "]"
    if n == "eqArr":
        return "eqs[" + ";".join(linear(c) for c in el.findall(q("m:e"))) + "]"
    if n == "d":
        return "(" + ",".join(linear(c) for c in el.findall(q("m:e"))) + ")"
    if n in ("rPr", "ctrlPr", "fPr", "radPr", "naryPr", "dPr", "mPr", "eqArrPr", "sSubPr", "sSupPr", "limLowPr", "limUppPr", "oMathParaPr"):
        return ""
    return "".join(linear(c) for c in el)


def formulas(els: list) -> list[str]:
    """Linear text of every formula (m:oMath) in a slice, in order.

    @param els Probe slice.
    @returns Formula strings.
    """
    out = []
    for el in els:
        for om in el.iter(q("m:oMath")):
            if any(a.tag == q("m:oMath") for a in om.iterancestors()):
                continue
            out.append(linear(om))
    return out


def formula_els(els: list) -> list:
    """Top-level m:oMath elements of a slice.

    @param els Probe slice.
    @returns Elements in order.
    """
    return [om for el in els for om in el.iter(q("m:oMath")) if not any(a.tag == q("m:oMath") for a in om.iterancestors())]
