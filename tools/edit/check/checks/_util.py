"""C05–C07 共用的节、页眉页脚与表格辅助函数."""
from lxml import etree

from ..docx import Docx, NS, q, text, val


def slice_sects(d: Docx, pid: str) -> list[etree._Element]:
    """探针切片内的全部 sectPr（段落内的与正文末尾的），按文档顺序.

    @param d 文档包.
    @param pid 探针编号.
    @returns 节属性列表；切片内没有时退回 section_of 的结果.
    """
    out = []
    for el in d.probe(pid):
        if el.tag == q("w:sectPr"):
            out.append(el)
        out.extend(el.xpath(".//w:sectPr", namespaces=NS))
    if not out:
        s = d.section_of(pid)
        out = [s] if s is not None else []
    return out


def para_sect(d: Docx, pid: str, needle: str) -> etree._Element | None:
    """包含某段文字的段落所属节的 sectPr（该段落之后第一个 sectPr）.

    @param d 文档包.
    @param pid 探针编号.
    @param needle 段落文字片段.
    @returns 节属性；找不到段落时为 None.
    """
    hit = False
    for el in d.probe(pid):
        if not hit and needle in text(el):
            hit = True
        if hit:
            s = el if el.tag == q("w:sectPr") else el.find(f"{q('w:pPr')}/{q('w:sectPr')}")
            if s is not None:
                return s
    return d.section_of(pid) if hit else None


def effective_refs(d: Docx, sect: etree._Element) -> dict[tuple[str, str], etree._Element | None]:
    """某节实际生效的页眉页脚 part：没有自己的引用时沿用前一节.

    @param d 文档包.
    @param sect 目标节属性.
    @returns 以 (header|footer, default|first|even) 为键的 part 根元素.
    """
    cur: dict[tuple[str, str], str] = {}
    rels = d.rels()
    all_sects = d.body.xpath(".//w:sectPr", namespaces=NS)
    for s in all_sects:
        for ref in s:
            tag = etree.QName(ref).localname
            if tag in ("headerReference", "footerReference"):
                kind = "header" if tag.startswith("header") else "footer"
                cur[(kind, val(ref, "w:type") or "default")] = ref.get(q("r:id"))
        if s is sect:
            break
    out = {}
    for key, rid in cur.items():
        target = rels.get(rid)
        out[key] = d.xml(target[0]) if target else None
    return out


def own_story(d: Docx, sect: etree._Element, kind: str, which: str = "default") -> etree._Element | None:
    """节自己引用的页眉/页脚 part（不含沿用）.

    @param d 文档包.
    @param sect 节属性.
    @param kind header 或 footer.
    @param which default、first 或 even.
    @returns part 根元素或 None.
    """
    return d.story(sect, kind, which)


def has_image(root: etree._Element) -> bool:
    """部分内是否有真正引用了图片数据的图形.

    @param root 页眉页脚 part 或任何元素.
    @returns 有带关系 id 的 v:imagedata 或 a:blip 时为 True.
    """
    for n in root.iter("{%s}imagedata" % NS["v"]):
        if n.get(q("r:id")) or n.get("{urn:schemas-microsoft-com:office:office}relid"):
            return True
    return any(n.get(q("r:embed")) for n in root.iter(q("a:blip")))


def watermark_texts(root: etree._Element) -> set[str]:
    """部分内的文字水印文字（VML 艺术字或衬于文字下方的 DrawingML 文本）.

    @param root 页眉页脚 part.
    @returns 去掉空白的水印文字集合.
    """
    out = {t.get("string") for t in root.iter("{%s}textpath" % NS["v"]) if t.get("string")}
    for anc in root.iter("{%s}anchor" % NS["wp"]):
        if anc.get("behindDoc") == "1":
            out.add("".join(text(anc).split()))
    return {t for t in out if t}


def num(v: str | None, default: int | None = None) -> int | None:
    """把属性值转成整数.

    @param v 属性文本.
    @param default 转换失败时的值.
    @returns 整数或 default.
    """
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return default


def flat(root: etree._Element) -> str:
    """把页眉页脚内容按顺序展开为文字，域以 ``{PAGE}`` 这样的记号表示并略去域结果缓存.

    @param root 页眉页脚 part 或段落.
    @returns 展开后的文字，段落间以换行分隔.
    """
    out: list[str] = []
    state = {"depth": 0, "instr": "", "mode": ""}
    stack: list[dict] = []

    def walk(el):
        tag = etree.QName(el).localname
        if tag == "p" and out and out[-1] != "\n":
            out.append("\n")
        if tag == "fldSimple":
            name = (el.get(q("w:instr")) or "").split()
            out.append("{" + (name[0] if name else "?") + "}")
            return
        if tag == "fldChar":
            kind = val(el, "w:fldCharType")
            if kind == "begin":
                stack.append({"instr": "", "mode": "instr"})
            elif kind == "separate" and stack:
                stack[-1]["mode"] = "result"
                words = stack[-1]["instr"].split()
                out.append("{" + (words[0] if words else "?") + "}")
            elif kind == "end" and stack:
                f = stack.pop()
                if f["mode"] == "instr":
                    words = f["instr"].split()
                    out.append("{" + (words[0] if words else "?") + "}")
            return
        if tag == "instrText" and stack:
            stack[-1]["instr"] += el.text or ""
            return
        if tag == "t" and not (stack and stack[-1]["mode"] in ("instr", "result")):
            out.append(el.text or "")
            return
        for c in el:
            walk(c)
    walk(root)
    return "".join(out)


def tables(d: Docx, pid: str) -> list[etree._Element]:
    """探针切片内的顶层表格.

    @param d 文档包.
    @param pid 探针编号.
    @returns 表格元素列表.
    """
    return [e for e in d.probe(pid) if e.tag == q("w:tbl")]


def layout(tbl: etree._Element) -> list[list[dict]]:
    """把表格展开为逐行的单元格列表（含起始网格列、跨列与纵向合并状态）.

    @param tbl 表格元素.
    @returns 每行一个列表，单元格为 {col, span, vm, text, tc}；vm 为 None、restart 或 continue.
    """
    rows = []
    for tr in tbl.findall(q("w:tr")):
        pr = tr.find(q("w:trPr"))
        gb = pr.find(q("w:gridBefore")) if pr is not None else None
        col = num(val(gb), 0) if gb is not None else 0
        row = []
        for tc in tr.findall(q("w:tc")):
            tp = tc.find(q("w:tcPr"))
            gs = tp.find(q("w:gridSpan")) if tp is not None else None
            span = num(val(gs), 1) if gs is not None else 1
            vm = tp.find(q("w:vMerge")) if tp is not None else None
            row.append({"col": col, "span": span, "vm": None if vm is None else (val(vm) or "continue"),
                        "text": text(tc), "tc": tc})
            col += span
        rows.append(row)
    return rows


def merge_signature(tbl: etree._Element) -> tuple[set, set]:
    """表格的合并结构：横向合并 (行, 列, 跨度) 与纵向合并 (行, 列) 两个集合.

    @param tbl 表格元素.
    @returns (横向合并集合, 纵向合并集合).
    """
    h, v = set(), set()
    for ri, row in enumerate(layout(tbl)):
        for c in row:
            if c["span"] > 1:
                h.add((ri, c["col"], c["span"]))
            if c["vm"]:
                v.add((ri, c["col"]))
    return h, v
