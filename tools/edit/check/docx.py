"""Read a DOCX package and cut it into probe slices for edit checks.

Every probe document starts each probe with a title paragraph whose text begins with the probe id
(``C01-03  下划线类型``). A probe's slice is the run of body elements from its title to the next title,
so checks look only at the probe's own page even when a product rewrites ids, styles or run boundaries.
"""
from __future__ import annotations

import re
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS = {
    "w": W, "r": R,
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "v": "urn:schemas-microsoft-com:vml",
    "w14": "http://schemas.microsoft.com/office/word/2010/wordml",
    "wps": "http://schemas.microsoft.com/office/word/2010/wordprocessingShape",
    "pr": "http://schemas.openxmlformats.org/package/2006/relationships",
}
PROBE_TITLE = re.compile(r"^\s*(C\d\d-\d\d)\b")


def q(tag: str) -> str:
    """Expand a prefixed tag such as ``w:p`` to Clark notation.

    @param tag Prefixed name.
    @returns The ``{namespace}local`` name lxml uses.
    """
    prefix, local = tag.split(":")
    return f"{{{NS[prefix]}}}{local}"


def text(el: etree._Element) -> str:
    """Concatenate the visible text of an element: w:t, plus tabs and math text.

    @param el Any element.
    @returns Its text.
    """
    out = []
    for node in el.iter(q("w:t"), q("m:t"), q("w:tab"), q("w:delText")):
        if node.tag == q("w:tab"):
            out.append("\t")
        elif node.tag != q("w:delText"):
            out.append(node.text or "")
    return "".join(out)


def val(el: etree._Element | None, attr: str = "w:val") -> str | None:
    """Read an attribute, by default w:val.

    @param el Element or None.
    @param attr Prefixed attribute name.
    @returns The value, or None when the element or attribute is missing.
    """
    if el is None:
        return None
    return el.get(q(attr))


@dataclass
class Docx:
    """A DOCX package with its parsed parts."""

    path: Path
    """File the package was read from."""
    parts: dict[str, bytes] = field(default_factory=dict)
    """Raw bytes of every package entry by name."""
    _xml: dict[str, etree._Element] = field(default_factory=dict)
    """Parsed XML parts, filled on first use."""

    @classmethod
    def open(cls, path: Path) -> "Docx":
        """Read a package.

        @param path DOCX file.
        @returns The package.
        """
        with zipfile.ZipFile(path) as z:
            return cls(Path(path), {n: z.read(n) for n in z.namelist()})

    def xml(self, name: str) -> etree._Element | None:
        """Parse one part.

        @param name Entry name such as ``word/document.xml``.
        @returns The root element, or None when the part is missing.
        """
        if name not in self._xml:
            if name not in self.parts:
                return None
            self._xml[name] = etree.fromstring(self.parts[name], etree.XMLParser(huge_tree=True, recover=True))
        return self._xml[name]

    @property
    def body(self) -> etree._Element:
        """The w:body element of the main document."""
        return self.xml("word/document.xml").find(q("w:body"))

    def rels(self, part: str = "word/document.xml") -> dict[str, tuple[str, str]]:
        """Relationships of a part.

        @param part Source part name.
        @returns Target part name and relationship type by id.
        """
        folder, name = part.rsplit("/", 1)
        root = self.xml(f"{folder}/_rels/{name}.rels")
        if root is None:
            return {}
        out = {}
        for rel in root:
            target = rel.get("Target")
            if rel.get("TargetMode") != "External" and not target.startswith("/"):
                target = f"{folder}/{target}"
            out[rel.get("Id")] = (target.lstrip("/"), rel.get("Type").rsplit("/", 1)[-1])
        return out

    def probe(self, probe_id: str) -> list[etree._Element]:
        """Body elements of one probe, from its title paragraph to the next probe title.

        @param probe_id Probe id such as ``C01-03``.
        @returns The elements in order; empty when the title is not found.
        """
        out: list[etree._Element] = []
        inside = False
        for el in self.body:
            title = PROBE_TITLE.match(text(el)) if el.tag == q("w:p") else None
            if title:
                if inside:
                    break
                inside = title.group(1) == probe_id
            if inside:
                out.append(el)
        return out

    def section_of(self, probe_id: str) -> etree._Element | None:
        """The w:sectPr that ends the section containing the probe title.

        @param probe_id Probe id.
        @returns The section properties, the body's final w:sectPr for the last section.
        """
        started = False
        for el in self.body:
            if el.tag == q("w:p") and not started and (m := PROBE_TITLE.match(text(el))) and m.group(1) == probe_id:
                started = True
            if started:
                sect = el.find(f"{q('w:pPr')}/{q('w:sectPr')}") if el.tag == q("w:p") else None
                if sect is not None:
                    return sect
                if el.tag == q("w:sectPr"):
                    return el
        return self.body.find(q("w:sectPr"))

    def story(self, sect: etree._Element, kind: str, which: str = "default") -> etree._Element | None:
        """Header or footer part referenced by a section.

        @param sect Section properties.
        @param kind ``header`` or ``footer``.
        @param which ``default``, ``first`` or ``even``.
        @returns The part's root element, or None when the section has no such reference.
        """
        for ref in sect.findall(q(f"w:{kind}Reference")):
            if val(ref, "w:type") == which:
                target = self.rels().get(ref.get(q("r:id")))
                return self.xml(target[0]) if target else None
        return None

    def style(self, style_id: str) -> etree._Element | None:
        """A style definition by id.

        @param style_id Style id.
        @returns The w:style element, or None.
        """
        root = self.xml("word/styles.xml")
        if root is None:
            return None
        for s in root.findall(q("w:style")):
            if s.get(q("w:styleId")) == style_id:
                return s
        return None

    def style_named(self, name: str) -> etree._Element | None:
        """A style definition by its display name (case-insensitive), such as ``heading 2`` or ``Normal``.

        @param name Style name.
        @returns The w:style element, or None.
        """
        root = self.xml("word/styles.xml")
        for s in root.findall(q("w:style")) if root is not None else []:
            if (val(s.find(q("w:name"))) or "").lower() == name.lower():
                return s
        return None


def paragraphs(elements: list[etree._Element]) -> list[etree._Element]:
    """All paragraphs inside a slice, including those in tables, text boxes and content controls.

    @param elements Probe slice.
    @returns Paragraphs in document order.
    """
    out = []
    for el in elements:
        out.extend([el] if el.tag == q("w:p") else el.iter(q("w:p")))
    return out


def find_paragraph(elements: list[etree._Element], needle: str) -> etree._Element | None:
    """First paragraph of a slice whose text contains a string.

    @param elements Probe slice.
    @param needle Text to look for.
    @returns The paragraph, or None.
    """
    return next((p for p in paragraphs(elements) if needle in text(p)), None)


def runs(el: etree._Element, needle: str | None = None) -> list[etree._Element]:
    """Runs under an element, optionally only those whose text contains a string.

    @param el Paragraph or any container.
    @param needle Text the run must contain; None for every run with text.
    @returns Runs in order.
    """
    return [r for r in el.iter(q("w:r")) if text(r) and (needle is None or needle in text(r))]


def rpr(run: etree._Element, prop: str) -> etree._Element | None:
    """A direct run property, such as ``w:u``.

    @param run Run.
    @param prop Prefixed property tag.
    @returns The property element, or None.
    """
    return run.find(f"{q('w:rPr')}/{q(prop)}")


def ppr(par: etree._Element, prop: str) -> etree._Element | None:
    """A direct paragraph property, such as ``w:jc``.

    @param par Paragraph.
    @param prop Prefixed property tag.
    @returns The property element, or None.
    """
    return par.find(f"{q('w:pPr')}/{q(prop)}")


def xml(el: etree._Element, limit: int = 4000) -> str:
    """Serialize an element for diagnostics.

    @param el Element.
    @param limit Maximum characters.
    @returns Pretty-printed XML, cut at the limit.
    """
    return etree.tostring(el, encoding="unicode", pretty_print=True)[:limit]
