"""分节、页眉页脚部件与表格的共用构件：sectPr、hdr/ftr 部件登记、带格式的表格单元。"""
from __future__ import annotations

from ooxml import SETTINGS, W_NS, para

HEADER_CT = "application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"
FOOTER_CT = "application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"
REL_BASE = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

GRID = '<w:docGrid w:type="lines" w:linePitch="312"/>'
A4 = (11906, 16838)

HF_STYLES = (
    '<w:style w:type="paragraph" w:styleId="Header"><w:name w:val="header"/><w:basedOn w:val="Normal"/>'
    '<w:uiPriority w:val="99"/><w:unhideWhenUsed/><w:pPr><w:tabs><w:tab w:val="center" w:pos="4153"/>'
    '<w:tab w:val="right" w:pos="8306"/></w:tabs><w:snapToGrid w:val="0"/><w:jc w:val="center"/></w:pPr>'
    '<w:rPr><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="Footer"><w:name w:val="footer"/><w:basedOn w:val="Normal"/>'
    '<w:uiPriority w:val="99"/><w:unhideWhenUsed/><w:pPr><w:tabs><w:tab w:val="center" w:pos="4153"/>'
    '<w:tab w:val="right" w:pos="8306"/></w:tabs><w:snapToGrid w:val="0"/><w:jc w:val="left"/></w:pPr>'
    '<w:rPr><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr></w:style>'
)

TABLE_STYLES = (
    '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/>'
    '<w:uiPriority w:val="99"/><w:semiHidden/><w:unhideWhenUsed/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/>'
    '<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/>'
    '<w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
    '<w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/><w:basedOn w:val="TableNormal"/>'
    '<w:uiPriority w:val="39"/><w:tblPr><w:tblBorders>'
    + "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
              for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
    + '</w:tblBorders></w:tblPr></w:style>'
)

LOOK = '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/>'


def sect_pr(*, refs: str = "", kind: str = "nextPage", size: tuple[int, int] = A4, landscape: bool = False,
            margins: tuple[int, int, int, int] = (1440, 1440, 1440, 1440), header: int = 851, footer: int = 992,
            gutter: int = 0, borders: str = "", ln_num: str = "", pg_num: str = "",
            cols: str = '<w:cols w:space="425"/>', v_align: str = "", title_pg: bool = False, grid: str = GRID) -> str:
    """Return section properties in schema order.

    @param refs headerReference/footerReference XML.
    @param kind Section start type; nextPage is Word's implicit default and is omitted.
    @param size Page width and height in twips.
    @param landscape Whether the page is landscape.
    @param margins Top, right, bottom and left margins in twips.
    @param header Header distance from the page edge.
    @param footer Footer distance from the page edge.
    @param gutter Gutter width.
    @param borders w:pgBorders XML.
    @param ln_num w:lnNumType XML.
    @param pg_num w:pgNumType XML.
    @param cols w:cols XML.
    @param v_align Vertical alignment value (center, bottom, both).
    @param title_pg Whether the first page has its own header and footer.
    @param grid w:docGrid XML.
    @returns w:sectPr XML.
    """
    top, right, bottom, left = margins
    orient = ' w:orient="landscape"' if landscape else ""
    return (f"<w:sectPr>{refs}" + (f'<w:type w:val="{kind}"/>' if kind != "nextPage" else "")
            + f'<w:pgSz w:w="{size[0]}" w:h="{size[1]}"{orient}/>'
            f'<w:pgMar w:top="{top}" w:right="{right}" w:bottom="{bottom}" w:left="{left}" '
            f'w:header="{header}" w:footer="{footer}" w:gutter="{gutter}"/>'
            f"{borders}{ln_num}{pg_num}{cols}" + (f'<w:vAlign w:val="{v_align}"/>' if v_align else "")
            + ("<w:titlePg/>" if title_pg else "") + f"{grid}</w:sectPr>")


def end_section(content: str, sect: str, ppr: str = "") -> str:
    """Return the paragraph that closes a section.

    @param content Paragraph runs or plain text.
    @param sect w:sectPr XML from sect_pr().
    @param ppr Other paragraph properties placed before the section properties.
    @returns w:p XML.
    """
    return para(content, ppr + sect)


def settings_with(head: str = "", tail: str = "") -> str:
    """Return the default settings with extra elements in schema order.

    @param head Elements that precede w:defaultTabStop (displayBackgroundShape, mirrorMargins...).
    @param tail Elements between w:defaultTabStop and w:characterSpacingControl (evenAndOddHeaders...).
    @returns Full settings.xml.
    """
    s = SETTINGS.replace("<w:defaultTabStop", head + "<w:defaultTabStop", 1)
    return s.replace("<w:characterSpacingControl", tail + "<w:characterSpacingControl", 1)


class Package:
    """Collects header/footer parts, their relationships and content types for one category."""

    def __init__(self) -> None:
        """Start with no extra parts."""
        self.parts: dict[str, bytes] = {}
        self.rels: list[str] = []
        self.content_types: list[tuple[str, str]] = []
        self._count = {"header": 0, "footer": 0}

    def story(self, kind: str, body: str, rels: str = "") -> str:
        """Register a header or footer part.

        @param kind header or footer.
        @param body Block XML of the story.
        @param rels Relationship elements of the part's own .rels file.
        @returns Relationship id of the part in document.xml.rels.
        """
        self._count[kind] += 1
        n = self._count[kind]
        name, rid = f"{kind}{n}.xml", f"rId{kind.capitalize()}{n}"
        tag = "w:hdr" if kind == "header" else "w:ftr"
        self.parts[f"word/{name}"] = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                                      f"<{tag} {W_NS}>{body}</{tag}>").encode()
        if rels:
            self.parts[f"word/_rels/{name}.rels"] = (
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{rels}</Relationships>'
            ).encode()
        self.content_types.append((f"/word/{name}", HEADER_CT if kind == "header" else FOOTER_CT))
        self.rels.append(f'<Relationship Id="{rid}" Type="{REL_BASE}/{kind}" Target="{name}"/>')
        return rid


def ref(kind: str, slot: str, rid: str) -> str:
    """Return a header or footer reference.

    @param kind header or footer.
    @param slot default, first or even.
    @param rid Relationship id from Package.story().
    @returns w:headerReference or w:footerReference XML.
    """
    return f'<w:{kind}Reference w:type="{slot}" r:id="{rid}"/>'


def tc(content: str | list[str], width: int, tcpr: str = "", width_type: str = "dxa") -> str:
    """Return a table cell.

    @param content Plain text, paragraph/table XML, or a list of those.
    @param width Cell width.
    @param tcpr w:tcPr children after w:tcW, in schema order.
    @param width_type dxa, pct or auto.
    @returns w:tc XML.
    """
    items = content if isinstance(content, list) else [content]
    body = "".join("<w:p/>" if not c else c if c.startswith(("<w:p", "<w:tbl")) else para(c) for c in items)
    if not body.endswith("</w:p>") and not body.endswith("<w:p/>"):
        body += "<w:p/>"
    return f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="{width_type}"/>{tcpr}</w:tcPr>{body}</w:tc>'


def tr(cells: list[str], trpr: str = "") -> str:
    """Return a table row.

    @param cells w:tc XML elements.
    @param trpr w:trPr children in schema order.
    @returns w:tr XML.
    """
    return f'<w:tr>{"<w:trPr>" + trpr + "</w:trPr>" if trpr else ""}{"".join(cells)}</w:tr>'


def tbl(rows: list[str], grid: list[int], tblpr: str = "", *, style: str = "TableGrid",
        width: str | None = None, look: str = LOOK, floating: str = "") -> str:
    """Return a table the way Word writes an inserted table.

    @param rows w:tr XML elements.
    @param grid Grid column widths in twips.
    @param tblpr w:tblPr children between w:tblW and w:tblLook, in schema order.
    @param style Table style id; empty for none.
    @param width w:tblW XML; defaults to auto width.
    @param look w:tblLook XML.
    @param floating w:tblpPr and w:tblOverlap XML of a floating table.
    @returns w:tbl XML.
    """
    head = (f'<w:tblStyle w:val="{style}"/>' if style else "") + floating
    tblw = width or '<w:tblW w:w="0" w:type="auto"/>'
    cols = "".join(f'<w:gridCol w:w="{w}"/>' for w in grid)
    return f'<w:tbl><w:tblPr>{head}{tblw}{tblpr}{look}</w:tblPr><w:tblGrid>{cols}</w:tblGrid>{"".join(rows)}</w:tbl>'
