"""Assemble a minimal WordprocessingML package from body XML and optional parts.

Probe sources only describe document content; Word normalizes the package when
`word_normalize.applescript` re-saves it, so the published file carries Word's
own serialization.
"""
from __future__ import annotations

import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

W_NS = (
    'xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" '
    'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
    'xmlns:o="urn:schemas-microsoft-com:office:office" '
    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
    'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" '
    'xmlns:v="urn:schemas-microsoft-com:vml" '
    'xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing" '
    'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
    'xmlns:w10="urn:schemas-microsoft-com:office:word" '
    'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
    'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" '
    'xmlns:w15="http://schemas.microsoft.com/office/word/2012/wordml" '
    'xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup" '
    'xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape" '
    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
    'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" '
    'mc:Ignorable="w14 w15 wp14"'
)

A4_SECT = (
    '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
    '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" '
    'w:header="851" w:footer="992" w:gutter="0"/>'
    '<w:cols w:space="425"/><w:docGrid w:type="lines" w:linePitch="312"/></w:sectPr>'
)

DEFAULT_STYLES = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles {W_NS}>
<w:docDefaults><w:rPrDefault><w:rPr>
<w:rFonts w:ascii="Times New Roman" w:eastAsia="宋体" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>
<w:kern w:val="2"/><w:sz w:val="21"/><w:szCs w:val="21"/><w:lang w:val="en-US" w:eastAsia="zh-CN" w:bidi="ar-SA"/>
</w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:jc w:val="both"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/><w:pPr><w:widowControl w:val="0"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="ProbeTitle"><w:name w:val="Probe Title"/><w:basedOn w:val="Normal"/><w:qFormat/>
<w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="4" w:color="808080"/></w:pBdr><w:spacing w:after="120"/></w:pPr>
<w:rPr><w:rFonts w:ascii="Arial" w:eastAsia="黑体" w:hAnsi="Arial"/><w:b/><w:color w:val="404040"/><w:sz w:val="24"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="ProbeCheck"><w:name w:val="Probe Check"/><w:basedOn w:val="Normal"/><w:qFormat/>
<w:pPr><w:spacing w:after="240"/></w:pPr><w:rPr><w:color w:val="7F7F7F"/><w:sz w:val="18"/></w:rPr></w:style>
<w:style w:type="character" w:default="1" w:styleId="DefaultParagraphFont"><w:name w:val="Default Paragraph Font"/><w:uiPriority w:val="1"/><w:semiHidden/></w:style>
{{extra}}
</w:styles>'''


SETTINGS = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    '<w:defaultTabStop w:val="420"/><w:characterSpacingControl w:val="compressPunctuation"/>'
    '<w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat>'
    '</w:settings>'
)


def run(text: str, rpr: str = "") -> str:
    """Return a run with optional run properties.

    @param text Visible text; spaces are preserved.
    @param rpr Inner XML of w:rPr.
    @returns w:r XML.
    """
    props = f"<w:rPr>{rpr}</w:rPr>" if rpr else ""
    return f'<w:r>{props}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def para(content: str, ppr: str = "", style: str | None = None) -> str:
    """Return a paragraph.

    @param content Run XML, or plain text when it does not start with '<'.
    @param ppr Inner XML of w:pPr after the style reference.
    @param style Paragraph style id.
    @returns w:p XML.
    """
    if not content.startswith("<"):
        content = run(content)
    head = (f'<w:pStyle w:val="{style}"/>' if style else "") + ppr
    return f'<w:p>{"<w:pPr>" + head + "</w:pPr>" if head else ""}{content}</w:p>'


def probe_page(probe: dict, body: str, first: bool) -> str:
    """Wrap one probe's content in its labelled page.

    @param probe Catalog entry with id, name and optional check.
    @param body Probe content XML.
    @param first Whether this is the first page (no page break before it).
    @returns Block XML for the page.
    """
    title_ppr = "" if first else "<w:pageBreakBefore/>"
    out = para(run(f'{probe["id"]}  {probe["name"]}'), title_ppr, "ProbeTitle")
    out += para(f'判定：{probe.get("check", probe["name"] + "与 Word 一致")}', style="ProbeCheck")
    return out + body


def write_package(path: Path, body: str, *, styles_extra: str = "", numbering: str | None = None,
                  sect: str = A4_SECT, extra_parts: dict[str, bytes] | None = None,
                  extra_rels: str = "", content_types: list[tuple[str, str]] | None = None,
                  settings: str | None = None, package_rels_extra: str = "", background: str = "") -> None:
    """Write a .docx package.

    @param path Output file.
    @param body Block XML of w:body without the final section properties.
    @param styles_extra Additional w:style elements.
    @param numbering Full numbering.xml, when lists are used.
    @param sect Final w:sectPr XML.
    @param extra_parts Additional package parts keyed by zip path.
    @param extra_rels Additional Relationship elements of document.xml.rels.
    @param content_types Additional (PartName, ContentType) overrides for extra parts.
    @param settings Full settings.xml replacing the default settings.
    @param package_rels_extra Additional Relationship elements of _rels/.rels, such as docProps.
    @param background w:background XML placed before w:body (page colour).
    """
    overrides = [
        ("/word/document.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"),
        ("/word/styles.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"),
        ("/word/settings.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"),
    ]
    rels = ['<Relationship Id="rIdSettings" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>',
            '<Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>']
    if numbering:
        overrides.append(("/word/numbering.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"))
        rels.append('<Relationship Id="rIdNumbering" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>')
    overrides += list(content_types or [])
    types_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Default Extension="png" ContentType="image/png"/>'
        + "".join(f'<Override PartName="{p}" ContentType="{t}"/>' for p, t in overrides)
        + "</Types>"
    )
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", types_xml)
        z.writestr("_rels/.rels",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
                   + package_rels_extra + "</Relationships>")
        z.writestr("word/_rels/document.xml.rels",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   + "".join(rels) + extra_rels + "</Relationships>")
        z.writestr("word/document.xml",
                   f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {W_NS}>{background}<w:body>{body}{sect}</w:body></w:document>')
        z.writestr("word/styles.xml", DEFAULT_STYLES.replace("{extra}", styles_extra))
        z.writestr("word/settings.xml", settings or SETTINGS)
        if numbering:
            z.writestr("word/numbering.xml", numbering)
        for name, data in (extra_parts or {}).items():
            z.writestr(name, data)
