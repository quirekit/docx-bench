"""DrawingML building blocks for probe categories: preview PNGs, pictures, shapes and their placement.

Sizes are EMU (1 cm = 360000). docPr ids come from one process-wide counter so every
drawing in a package has a unique id.
"""
from __future__ import annotations

import itertools
import math
import struct
import zlib

from helpers import Canvas

CM = 360000
PT = 12700
IMAGE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
URI_PIC = "http://schemas.openxmlformats.org/drawingml/2006/picture"
URI_WPS = "http://schemas.microsoft.com/office/word/2010/wordprocessingShape"
URI_WPG = "http://schemas.microsoft.com/office/word/2010/wordprocessingGroup"
URI_WPC = "http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas"

_ids = itertools.count(1)
_heights = itertools.count(251659264, 1024)


def next_id() -> int:
    """Return the next drawing object id.

    @returns Unique positive id for wp:docPr and shape cNvPr.
    """
    return next(_ids)


def color_png(label: str, base: tuple[int, int, int], width: int = 400, height: int = 300) -> bytes:
    """Render a test picture: tinted grid, colour blocks, distinct corner markers and a large label.

    The four corner colours (red, green, blue, yellow clockwise from top-left) make crop,
    rotation and flip visible.

    @param label Characters supported by helpers.GLYPHS, drawn large in the centre.
    @param base Background tint.
    @param width Width in pixels.
    @param height Height in pixels.
    @returns PNG bytes.
    """
    c = Canvas(width, height)
    c.rect(0, 0, width, height, base)
    grid = tuple(max(0, v - 40) for v in base)
    for x in range(0, width, 40):
        c.rect(x, 0, 1, height, grid)
    for y in range(0, height, 40):
        c.rect(0, y, width, 1, grid)
    c.rect(40, height - 100, 120, 40, (255, 255, 255))
    c.rect(180, height - 100, 80, 40, (64, 64, 64))
    for (x, y), rgb in zip([(0, 0), (width - 50, 0), (width - 50, height - 50), (0, height - 50)],
                           [(220, 40, 40), (40, 170, 70), (240, 200, 0), (40, 80, 220)]):
        c.rect(x, y, 50, 50, rgb)
    scale = 10
    c.text((width - len(label) * 6 * scale) // 2, 50, label, scale, (255, 255, 255))
    c.rect(0, 0, width, 2, (0, 0, 0))
    c.rect(0, height - 2, width, 2, (0, 0, 0))
    c.rect(0, 0, 2, height, (0, 0, 0))
    c.rect(width - 2, 0, 2, height, (0, 0, 0))
    return c.png()


def disc_png(size: int = 300, rgb: tuple[int, int, int] = (230, 120, 30)) -> bytes:
    """Render an RGBA disc on a transparent background, used for tight and through wrapping.

    @param size Width and height in pixels.
    @param rgb Disc colour.
    @returns PNG bytes.
    """
    r = size / 2
    rows = []
    for y in range(size):
        row = bytearray(b"\x00")
        for x in range(size):
            inside = math.hypot(x + 0.5 - r, y + 0.5 - r) <= r - 1
            ring = inside and math.hypot(x + 0.5 - r, y + 0.5 - r) > r - 12
            row += bytes((40, 40, 40, 255) if ring else (*rgb, 255) if inside else (0, 0, 0, 0))
        rows.append(bytes(row))

    def chunk(kind: bytes, data: bytes) -> bytes:
        """Return one PNG chunk.

        @param kind Chunk type.
        @param data Chunk payload.
        @returns Length, type, payload and CRC.
        """
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    header = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(b"".join(rows), 9))
            + chunk(b"IEND", b""))


def xfrm(cx: int, cy: int, x: int = 0, y: int = 0, rot: int = 0, flip_h: bool = False, flip_v: bool = False,
         tag: str = "a:xfrm", child: tuple[int, int, int, int] | None = None) -> str:
    """Return a 2D transform.

    @param cx Width.
    @param cy Height.
    @param x Left offset.
    @param y Top offset.
    @param rot Rotation in 60000ths of a degree.
    @param flip_h Horizontal flip.
    @param flip_v Vertical flip.
    @param tag Element name.
    @param child Group child offset and extent (x, y, cx, cy), for group transforms.
    @returns Transform XML.
    """
    attrs = (f' rot="{rot}"' if rot else "") + (' flipH="1"' if flip_h else "") + (' flipV="1"' if flip_v else "")
    inner = f'<a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/>'
    if child:
        inner += f'<a:chOff x="{child[0]}" y="{child[1]}"/><a:chExt cx="{child[2]}" cy="{child[3]}"/>'
    return f"<{tag}{attrs}>{inner}</{tag}>"


def solid(rgb: str) -> str:
    """Return a solid fill.

    @param rgb Hex colour.
    @returns a:solidFill XML.
    """
    return f'<a:solidFill><a:srgbClr val="{rgb}"/></a:solidFill>'


def line(rgb: str, width_pt: float = 1, extra: str = "") -> str:
    """Return an outline.

    @param rgb Hex colour.
    @param width_pt Line width in points.
    @param extra Children after the fill, such as a:prstDash or arrow ends.
    @returns a:ln XML.
    """
    return f'<a:ln w="{round(width_pt * PT)}">{solid(rgb)}{extra}</a:ln>'


def pic(rel: str, cx: int, cy: int, name: str, *, crop: tuple[int, int, int, int] | None = None, rot: int = 0,
        flip_h: bool = False, flip_v: bool = False, outline: str = "", child_xy: tuple[int, int] | None = None) -> str:
    """Return a picture element.

    @param rel Relationship id of the image part.
    @param cx Width.
    @param cy Height.
    @param name Display name.
    @param crop Source crop (left, top, right, bottom) in 1/1000 percent.
    @param rot Rotation in 60000ths of a degree.
    @param flip_h Horizontal flip.
    @param flip_v Vertical flip.
    @param outline Optional a:ln XML.
    @param child_xy Offset inside a group; None for a top-level picture.
    @returns pic:pic XML.
    """
    src = f'<a:srcRect l="{crop[0]}" t="{crop[1]}" r="{crop[2]}" b="{crop[3]}"/>' if crop else ""
    x, y = child_xy or (0, 0)
    pid = next_id() if child_xy else 0
    return (f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{pid}" name="{name}"/><pic:cNvPicPr><a:picLocks noChangeAspect="1"/>'
            f'</pic:cNvPicPr></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rel}"/>{src}<a:stretch><a:fillRect/></a:stretch>'
            f'</pic:blipFill><pic:spPr>{xfrm(cx, cy, x, y, rot, flip_h, flip_v)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'{outline}</pic:spPr></pic:pic>')


def body_pr(anchor: str = "t", wrap: str = "square", extra: str = "<a:noAutofit/>", attrs: str = "") -> str:
    """Return shape text body properties.

    @param anchor Vertical text anchor (t, ctr, b).
    @param wrap Text wrapping inside the shape (square or none).
    @param extra Children such as a:prstTxWarp and autofit.
    @param attrs Additional attributes.
    @returns wps:bodyPr XML.
    """
    return (f'<wps:bodyPr rot="0" vert="horz" wrap="{wrap}" lIns="91440" tIns="45720" rIns="91440" bIns="45720" '
            f'anchor="{anchor}" anchorCtr="0"{attrs}>{extra}</wps:bodyPr>')


def wsp(geom: str, cx: int, cy: int, *, fill: str = "", ln: str = "", text: str = "", txbx_id: int | None = None,
        linked: tuple[int, int] | None = None, text_box: bool = False, connector: str | None = None,
        child_xy: tuple[int, int] | None = None, name: str = "形状", rot: int = 0, flip_h: bool = False,
        flip_v: bool = False, body: str | None = None) -> str:
    """Return a Word shape.

    @param geom a:prstGeom or a:custGeom XML.
    @param cx Width.
    @param cy Height.
    @param fill Fill XML (a:solidFill, a:noFill, a:gradFill).
    @param ln Outline XML.
    @param text Block XML for w:txbxContent; empty for no text.
    @param txbx_id Story id when this text box starts a linked chain.
    @param linked (story id, sequence) for a linked continuation box without its own text.
    @param text_box Whether the shape is a text box rather than a shape with text.
    @param connector Connector non-visual XML (inner of wps:cNvCnPr); None for an ordinary shape.
    @param child_xy Offset inside a group or canvas; None for a top-level shape.
    @param name Display name inside groups and canvases.
    @param rot Rotation in 60000ths of a degree.
    @param flip_h Horizontal flip.
    @param flip_v Vertical flip.
    @param body Custom wps:bodyPr XML.
    @returns wps:wsp XML.
    """
    x, y = child_xy or (0, 0)
    nv = f'<wps:cNvPr id="{next_id()}" name="{name}"/>' if child_xy else ""
    nv += f"<wps:cNvCnPr>{connector}</wps:cNvCnPr>" if connector is not None else (
        '<wps:cNvSpPr txBox="1"/>' if text_box else "<wps:cNvSpPr/>")
    story = ""
    if text:
        sid = f' id="{txbx_id}"' if txbx_id is not None else ""
        story = f"<wps:txbx{sid}><w:txbxContent>{text}</w:txbxContent></wps:txbx>"
    elif linked:
        story = f'<wps:linkedTxbx id="{linked[0]}" seq="{linked[1]}"/>'
    return (f'<wps:wsp>{nv}<wps:spPr>{xfrm(cx, cy, x, y, rot, flip_h, flip_v)}{geom}{fill}{ln}</wps:spPr>'
            f'{story}{body if body is not None else body_pr("ctr" if not text_box else "t")}</wps:wsp>')


def prst(name: str, adj: str = "") -> str:
    """Return a preset geometry.

    @param name Preset shape name.
    @param adj Adjust value guides.
    @returns a:prstGeom XML.
    """
    return f'<a:prstGeom prst="{name}"><a:avLst>{adj}</a:avLst></a:prstGeom>'


def graphic(uri: str, data: str) -> str:
    """Return the a:graphic wrapper.

    @param uri Graphic data URI.
    @param data Graphic object XML.
    @returns a:graphic XML.
    """
    return f'<a:graphic><a:graphicData uri="{uri}">{data}</a:graphicData></a:graphic>'


def _doc_pr(name: str, descr: str = "") -> str:
    """Return a drawing's non-visual properties.

    @param name Object name.
    @param descr Alternative text.
    @returns wp:docPr XML.
    """
    alt = f' descr="{descr}"' if descr else ""
    return f'<wp:docPr id="{next_id()}" name="{name}"{alt}/>'


def inline(graphic_xml: str, cx: int, cy: int, name: str, lock_aspect: bool = True) -> str:
    """Return an inline drawing.

    @param graphic_xml a:graphic XML.
    @param cx Width.
    @param cy Height.
    @param name Object name.
    @param lock_aspect Whether to lock the aspect ratio.
    @returns wp:inline XML.
    """
    locks = '<a:graphicFrameLocks noChangeAspect="1"/>' if lock_aspect else ""
    return (f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:effectExtent l="0" t="0" r="0" b="0"/>{_doc_pr(name)}'
            f'<wp:cNvGraphicFramePr>{locks}</wp:cNvGraphicFramePr>{graphic_xml}</wp:inline>')


def position(relative: str, value: int | str) -> tuple[str, int | str]:
    """Return a position specification for anchor().

    @param relative relativeFrom value (page, margin, column, character, paragraph, line, ...).
    @param value Offset in EMU, or an alignment keyword (left, center, right, top, bottom, inside, outside).
    @returns (relativeFrom, offset or alignment).
    """
    return relative, value


def _pos(axis: str, spec: tuple[str, int | str]) -> str:
    """Return wp:positionH or wp:positionV.

    @param axis H or V.
    @param spec Result of position().
    @returns Position XML.
    """
    rel, val = spec
    inner = f"<wp:align>{val}</wp:align>" if isinstance(val, str) else f"<wp:posOffset>{val}</wp:posOffset>"
    return f'<wp:position{axis} relativeFrom="{rel}">{inner}</wp:position{axis}>'


POLY_OCTAGON = [(6300, 0), (15300, 0), (21600, 6300), (21600, 15300), (15300, 21600), (6300, 21600), (0, 15300), (0, 6300)]


def wrap(kind: str) -> str:
    """Return the wrapping element of an anchor.

    @param kind square, tight, through, topAndBottom or none.
    @returns Wrap XML.
    """
    if kind in ("tight", "through"):
        pts = POLY_OCTAGON + [POLY_OCTAGON[0]]
        poly = (f'<wp:wrapPolygon edited="1"><wp:start x="{pts[0][0]}" y="{pts[0][1]}"/>'
                + "".join(f'<wp:lineTo x="{x}" y="{y}"/>' for x, y in pts[1:]) + "</wp:wrapPolygon>")
        tag = "wrapTight" if kind == "tight" else "wrapThrough"
        return f'<wp:{tag} wrapText="bothSides">{poly}</wp:{tag}>'
    if kind == "square":
        return '<wp:wrapSquare wrapText="bothSides"/>'
    if kind == "topAndBottom":
        return "<wp:wrapTopAndBottom/>"
    return "<wp:wrapNone/>"


def anchor(graphic_xml: str, cx: int, cy: int, name: str, h: tuple[str, int | str], v: tuple[str, int | str],
           wrap_kind: str = "square", behind: bool = False, lock_aspect: bool = True) -> str:
    """Return a floating drawing.

    @param graphic_xml a:graphic XML.
    @param cx Width.
    @param cy Height.
    @param name Object name.
    @param h Horizontal position from position().
    @param v Vertical position from position().
    @param wrap_kind square, tight, through, topAndBottom or none.
    @param behind Whether the object is behind text (only meaningful with wrap none).
    @param lock_aspect Whether to lock the aspect ratio.
    @returns wp:anchor XML.
    """
    dist = 'distT="0" distB="0" distL="114300" distR="114300"'
    locks = '<a:graphicFrameLocks noChangeAspect="1"/>' if lock_aspect else ""
    return (f'<wp:anchor {dist} simplePos="0" relativeHeight="{next(_heights)}" behindDoc="{int(behind)}" '
            f'locked="0" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/>{_pos("H", h)}{_pos("V", v)}'
            f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>{wrap(wrap_kind)}'
            f'{_doc_pr(name)}<wp:cNvGraphicFramePr>{locks}</wp:cNvGraphicFramePr>{graphic_xml}</wp:anchor>')


def drawing(placed: str, requires: str | None = None) -> str:
    """Return a run holding a drawing, wrapped in mc:AlternateContent for Word 2010 objects.

    @param placed wp:inline or wp:anchor XML.
    @param requires Markup-compatibility namespace prefix (wps, wpg, wpc) or None for pictures and charts.
    @returns w:r XML.
    """
    d = f"<w:drawing>{placed}</w:drawing>"
    if requires:
        d = f'<mc:AlternateContent><mc:Choice Requires="{requires}">{d}</mc:Choice></mc:AlternateContent>'
    return f"<w:r>{d}</w:r>"


def picture_run(rel: str, cx: int, cy: int, name: str, **kw) -> str:
    """Return a run with an inline picture.

    @param rel Relationship id of the image.
    @param cx Width.
    @param cy Height.
    @param name Object name.
    @param kw Options forwarded to pic().
    @returns w:r XML.
    """
    return drawing(inline(graphic(URI_PIC, pic(rel, cx, cy, name, **kw)), cx, cy, name))


def image_rel(rel: str, target: str) -> str:
    """Return an image relationship of document.xml.

    @param rel Relationship id.
    @param target Target relative to word/.
    @returns Relationship XML.
    """
    return f'<Relationship Id="{rel}" Type="{IMAGE_REL}" Target="{target}"/>'
