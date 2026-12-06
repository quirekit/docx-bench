"""Shared building blocks for probe categories: fields, tables, preview images and legacy objects."""
from __future__ import annotations

import struct
import zlib
from xml.sax.saxutils import escape

from ooxml import para, run

SHAPETYPE_75 = (
    '<v:shapetype id="_x0000_t75" coordsize="21600,21600" o:spt="75" o:preferrelative="t" '
    'path="m@4@5l@4@11@9@11@9@5xe" filled="f" stroked="f"><v:stroke joinstyle="miter"/>'
    '<v:formulas><v:f eqn="if lineDrawn pixelLineWidth 0"/><v:f eqn="sum @0 1 0"/><v:f eqn="sum 0 0 @1"/>'
    '<v:f eqn="prod @2 1 2"/><v:f eqn="prod @3 21600 pixelWidth"/><v:f eqn="prod @3 21600 pixelHeight"/>'
    '<v:f eqn="sum @0 0 1"/><v:f eqn="prod @6 1 2"/><v:f eqn="prod @7 21600 pixelWidth"/>'
    '<v:f eqn="sum @8 21600 0"/><v:f eqn="prod @7 21600 pixelHeight"/><v:f eqn="sum @10 21600 0"/></v:formulas>'
    '<v:path o:extrusionok="f" gradientshapeok="t" o:connecttype="rect"/><o:lock v:ext="edit" aspectratio="t"/></v:shapetype>'
)

IMAGE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"


def field(instr: str | list[str], result: str | None = None, result_rpr: str = "") -> str:
    """Return a complex field as runs.

    @param instr Field code text, or a list of pre-built instrText runs and plain strings.
    @param result Cached result text; None writes a field without a separate part (EQ, FORMCHECKBOX).
    @param result_rpr Run properties of the result run.
    @returns Run XML from fldChar begin to end.
    """
    parts = [instr] if isinstance(instr, str) else instr
    code = "".join(p if p.startswith("<") else f'<w:r><w:instrText xml:space="preserve">{escape(p)}</w:instrText></w:r>'
                   for p in parts)
    out = '<w:r><w:fldChar w:fldCharType="begin"/></w:r>' + code
    if result is not None:
        out += '<w:r><w:fldChar w:fldCharType="separate"/></w:r>' + run(result, result_rpr)
    return out + '<w:r><w:fldChar w:fldCharType="end"/></w:r>'


def instr_run(text: str, rpr: str) -> str:
    """Return one instrText run carrying its own formatting.

    @param text Field code fragment.
    @param rpr Inner XML of w:rPr.
    @returns w:r XML.
    """
    return f'<w:r><w:rPr>{rpr}</w:rPr><w:instrText xml:space="preserve">{escape(text)}</w:instrText></w:r>'


def table(rows: list[str], widths: list[int], tblpr_extra: str = "") -> str:
    """Return a bordered table.

    @param rows Pre-built w:tr XML (or row-level w:sdt) elements.
    @param widths Grid column widths in twips.
    @param tblpr_extra Additional w:tblPr children placed before the borders.
    @returns w:tbl XML.
    """
    borders = "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
                      for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
    grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    return (f'<w:tbl><w:tblPr>{tblpr_extra}<w:tblW w:w="{sum(widths)}" w:type="dxa"/><w:tblBorders>{borders}</w:tblBorders>'
            f'<w:tblLayout w:type="fixed"/><w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" '
            f'w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr><w:tblGrid>{grid}</w:tblGrid>{"".join(rows)}</w:tbl>')


def cell(content: str, width: int) -> str:
    """Return a table cell holding one paragraph unless content already contains paragraphs.

    @param content Paragraph XML, run XML or plain text.
    @param width Cell width in twips.
    @returns w:tc XML.
    """
    body = content if content.startswith("<w:p") else para(content)
    return f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/></w:tcPr>{body}</w:tc>'


def legacy_object(rel_id: str, shape_id: int, width_pt: float, height_pt: float, with_shapetype: bool) -> str:
    """Return a legacy OLE object run that only carries its VML preview picture.

    @param rel_id Relationship id of the preview image.
    @param shape_id Numeric suffix of the VML shape id.
    @param width_pt Display width in points.
    @param height_pt Display height in points.
    @param with_shapetype Whether to emit the picture shapetype definition.
    @returns w:r XML containing w:object.
    """
    shapetype = SHAPETYPE_75 if with_shapetype else ""
    return (f'<w:r><w:object w:dxaOrig="{round(width_pt * 20)}" w:dyaOrig="{round(height_pt * 20)}">{shapetype}'
            f'<v:shape id="_x0000_i{shape_id}" type="#_x0000_t75" style="width:{width_pt}pt;height:{height_pt}pt">'
            f'<v:imagedata r:id="{rel_id}" o:title=""/></v:shape></w:object></w:r>')


GLYPHS = {
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11100", "10010", "10001", "10001", "10001", "10010", "11100"],
    "x": ["00000", "00000", "10001", "01010", "00100", "01010", "10001"],
    "y": ["00000", "10001", "10001", "01111", "00001", "10001", "01110"],
    "r": ["00000", "00000", "10110", "11001", "10000", "10000", "10000"],
    "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"],
    "=": ["00000", "00000", "11111", "00000", "11111", "00000", "00000"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    " ": ["00000"] * 7,
}


class Canvas:
    """A white RGB bitmap that encodes itself as PNG."""

    def __init__(self, width: int, height: int) -> None:
        """Create a white canvas.

        @param width Width in pixels.
        @param height Height in pixels.
        """
        self.width, self.height = width, height
        self.px = [bytearray(b"\xff" * width * 3) for _ in range(height)]

    def rect(self, x: int, y: int, w: int, h: int, rgb: tuple[int, int, int]) -> None:
        """Fill a rectangle, clipped to the canvas.

        @param x Left edge.
        @param y Top edge.
        @param w Width.
        @param h Height.
        @param rgb Fill colour.
        """
        for yy in range(max(0, y), min(self.height, y + h)):
            row = self.px[yy]
            for xx in range(max(0, x), min(self.width, x + w)):
                row[xx * 3:xx * 3 + 3] = bytes(rgb)

    def text(self, x: int, y: int, text: str, scale: int, rgb: tuple[int, int, int] = (0, 0, 0)) -> int:
        """Draw text with the built-in 5x7 glyphs.

        @param x Left edge.
        @param y Top edge.
        @param text Characters present in GLYPHS.
        @param scale Pixel size of one glyph dot.
        @param rgb Text colour.
        @returns X position after the last glyph.
        """
        for ch in text:
            for gy, line in enumerate(GLYPHS[ch]):
                for gx, bit in enumerate(line):
                    if bit == "1":
                        self.rect(x + gx * scale, y + gy * scale, scale, scale, rgb)
            x += 6 * scale
        return x

    def png(self) -> bytes:
        """Encode the canvas.

        @returns PNG file bytes.
        """
        def chunk(kind: bytes, data: bytes) -> bytes:
            """Return one PNG chunk.

            @param kind Chunk type.
            @param data Chunk payload.
            @returns Length, type, payload and CRC.
            """
            return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

        raw = b"".join(b"\x00" + bytes(row) for row in self.px)
        header = struct.pack(">IIBBBBB", self.width, self.height, 8, 2, 0, 0, 0)
        return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")


def equation_preview() -> bytes:
    """Render a preview picture of x²+y²=r² as an old equation object would show it.

    @returns PNG bytes.
    """
    c = Canvas(240, 64)
    x = 12
    for base in "xyr":
        x = c.text(x, 22, base, 4)
        x = c.text(x - 4, 8, "2", 2) + 6
        if base != "r":
            x = c.text(x, 22, "+" if base == "x" else "=", 4) + 4
    return c.png()


def sheet_preview() -> bytes:
    """Render a preview picture of a small worksheet range.

    @returns PNG bytes.
    """
    cols, rows, cw, rh = 4, 4, 90, 30
    c = Canvas(cols * cw + 1, rows * rh + 1)
    c.rect(0, 0, cols * cw, rh, (230, 230, 230))
    c.rect(0, 0, cw, rows * rh, (230, 230, 230))
    for i in range(cols + 1):
        c.rect(i * cw, 0, 1, rows * rh + 1, (160, 160, 160))
    for j in range(rows + 1):
        c.rect(0, j * rh, cols * cw + 1, 1, (160, 160, 160))
    for i, label in enumerate(" ABC"):
        c.text(i * cw + 38, 8, label, 2)
    data = [["1", "120", "36.5", "4380"], ["2", "95", "42.0", "3990"], ["3", "215", "", "8370"]]
    for j, row in enumerate(data, start=1):
        c.text(38, j * rh + 8, row[0], 2)
        for i, val in enumerate(row[1:], start=1):
            if val:
                c.text((i + 1) * cw - 6 - len(val) * 12, j * rh + 8, val, 2)
    return c.png()
