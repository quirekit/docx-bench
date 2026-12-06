"""C17 文档级设置：限制编辑与只读推荐、Word 2003 兼容模式、文档属性与自定义属性、主题。

保护、兼容模式与主题都作用于整份文档，因此本类别的 settings.xml 同时带有只读保护（不设密码）、
建议只读与 compatibilityMode 11，所有探针页都在这些设置下显示。
"""
from helpers import cell, field, table
from ooxml import para, run

P_GAP = '<w:spacing w:after="200"/>'
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

SETTINGS = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    f'<w:settings xmlns:w="{W}" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
    '<w:writeProtection w:recommended="1"/>'
    '<w:documentProtection w:edit="readOnly" w:enforcement="1"/>'
    '<w:defaultTabStop w:val="420"/><w:drawingGridVerticalSpacing w:val="156"/>'
    '<w:characterSpacingControl w:val="compressPunctuation"/>'
    '<w:compat><w:spaceForUL/><w:balanceSingleByteDoubleByteWidth/><w:doNotLeaveBackslashAlone/><w:ulTrailSpace/>'
    '<w:doNotExpandShiftReturn/><w:adjustLineHeightInTable/><w:useFELayout/>'
    '<w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="11"/></w:compat>'
    '<w:themeFontLang w:val="en-US" w:eastAsia="zh-CN"/>'
    '<w:clrSchemeMapping w:bg1="light1" w:t1="dark1" w:bg2="light2" w:t2="dark2" w:accent1="accent1" w:accent2="accent2" '
    'w:accent3="accent3" w:accent4="accent4" w:accent5="accent5" w:accent6="accent6" w:hyperlink="hyperlink" '
    'w:followedHyperlink="followedHyperlink"/>'
    '</w:settings>'
)

CORE = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
    'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
    'xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
    '<dc:title>文档级设置探针</dc:title><dc:subject>兼容性测评</dc:subject><dc:creator>探针作者</dc:creator>'
    '<cp:keywords>探针; 文档属性</cp:keywords><dc:description>用于检验文档属性的读取与显示。</dc:description>'
    '<cp:lastModifiedBy>探针作者</cp:lastModifiedBy><cp:revision>3</cp:revision><cp:category>测评样例</cp:category>'
    '<dcterms:created xsi:type="dcterms:W3CDTF">2026-03-01T08:00:00Z</dcterms:created>'
    '<dcterms:modified xsi:type="dcterms:W3CDTF">2026-03-10T08:00:00Z</dcterms:modified>'
    '</cp:coreProperties>'
)

APP = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
    'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
    '<Template>Normal.dotm</Template><Application>Microsoft Office Word</Application>'
    '<Company>示例单位</Company><Manager>示例负责人</Manager></Properties>'
)

CUSTOM_FMTID = "{D5CDD505-2E9C-101B-9397-08002B2CF9AE}"
CUSTOM_PROPS = [("项目编号", "lpwstr", "PRJ-2026-001"), ("页数上限", "i4", "12"),
                ("已审核", "bool", "true"), ("截止日期", "filetime", "2026-06-30T00:00:00Z")]


def _custom_xml() -> str:
    """Return docProps/custom.xml.

    @returns Part XML.
    """
    props = "".join(f'<property fmtid="{CUSTOM_FMTID}" pid="{i}" name="{name}"><vt:{kind}>{value}</vt:{kind}></property>'
                    for i, (name, kind, value) in enumerate(CUSTOM_PROPS, start=2))
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/custom-properties" '
            'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">' + props + "</Properties>")


ACCENTS = ["2E7D32", "8E24AA", "F9A825", "00838F", "D84315", "5D4037"]


def _theme_xml() -> str:
    """Return a compact but complete Office theme with distinctive colours and fonts.

    @returns theme1.xml content.
    """
    accents = "".join(f'<a:accent{i}><a:srgbClr val="{c}"/></a:accent{i}>' for i, c in enumerate(ACCENTS, start=1))
    fill = '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
    line = ('<a:ln w="{w}" cap="flat" cmpd="sng" algn="ctr"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:prstDash val="solid"/><a:miter lim="800000"/></a:ln>')
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="探针主题"><a:themeElements>'
        '<a:clrScheme name="探针配色"><a:dk1><a:sysClr val="windowText" lastClr="000000"/></a:dk1>'
        '<a:lt1><a:sysClr val="window" lastClr="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="263238"/></a:dk2>'
        f'<a:lt2><a:srgbClr val="ECEFF1"/></a:lt2>{accents}'
        '<a:hlink><a:srgbClr val="0563C1"/></a:hlink><a:folHlink><a:srgbClr val="954F72"/></a:folHlink></a:clrScheme>'
        '<a:fontScheme name="探针字体">'
        '<a:majorFont><a:latin typeface="Georgia"/><a:ea typeface=""/><a:cs typeface=""/>'
        '<a:font script="Hans" typeface="黑体"/></a:majorFont>'
        '<a:minorFont><a:latin typeface="Verdana"/><a:ea typeface=""/><a:cs typeface=""/>'
        '<a:font script="Hans" typeface="楷体"/></a:minorFont></a:fontScheme>'
        '<a:fmtScheme name="探针效果">'
        f'<a:fillStyleLst>{fill * 3}</a:fillStyleLst>'
        f'<a:lnStyleLst>{line.format(w=6350)}{line.format(w=12700)}{line.format(w=19050)}</a:lnStyleLst>'
        f'<a:effectStyleLst>{"<a:effectStyle><a:effectLst/></a:effectStyle>" * 3}</a:effectStyleLst>'
        f'<a:bgFillStyleLst>{fill * 3}</a:bgFillStyleLst></a:fmtScheme>'
        '</a:themeElements><a:objectDefaults/><a:extraClrSchemeLst/></a:theme>'
    )


def _prop_row(label: str, instr: str, result: str) -> str:
    """Return a table row showing one property through a field.

    @param label Property label.
    @param instr Field code.
    @param result Cached field result.
    @returns w:tr XML.
    """
    return f"<w:tr>{cell(label, 3000)}{cell(para(field(instr, result)), 6000)}</w:tr>"


THEME_MAJOR = '<w:rFonts w:asciiTheme="majorHAnsi" w:eastAsiaTheme="majorEastAsia" w:hAnsiTheme="majorHAnsi"/>'
THEME_MINOR = '<w:rFonts w:asciiTheme="minorHAnsi" w:eastAsiaTheme="minorEastAsia" w:hAnsiTheme="minorHAnsi"/>'

PROBES = {
    "C17-01": "".join([
        para(run("本类别文档设置了“限制编辑：只读”（强制保护，未设密码）并勾选“建议以只读方式打开”。"
                 "打开时应提示建议只读；除下方高亮的例外区域外，正文不可编辑。"), P_GAP),
        para(run("这一段受保护，不能修改。"), P_GAP),
        para('<w:permStart w:id="1" w:edGrp="everyone"/>' + run("这一段是所有人可编辑的例外区域。") + '<w:permEnd w:id="1"/>', P_GAP),
        para(run("保护设置作用于整份文档，因此本类别的其他探针页同样处于只读状态。"), P_GAP),
    ]),
    "C17-02": "".join([
        para(run("本文档处于 Word 2003 兼容模式（compatibilityMode 11），并带有该模式常见的兼容选项。"), P_GAP),
        para(run("下划线包括行尾空格（ulTrailSpace）：") + run("带下划线的文字后有空格      ", '<w:u w:val="single"/>'), P_GAP),
        para(run("两端对齐的段落中使用手动换行时，换行前的一行不拉伸（doNotExpandShiftReturn）：这一行在手动换行处结束")
             + "<w:r><w:br/></w:r>" + run("换行后的第二行。"), P_GAP),
        para(run("表格中按兼容规则调整行高（adjustLineHeightInTable）：")),
        table([f"<w:tr>{cell('单元格一', 3000)}{cell('单元格二', 3000)}{cell('单元格三', 3000)}</w:tr>",
               f"<w:tr>{cell('网格对齐', 3000)}{cell('行高', 3000)}{cell('兼容模式', 3000)}</w:tr>"], [3000, 3000, 3000]),
        para(""),
    ]),
    "C17-03": para(run("下表的值来自文档属性域，缓存结果与 docProps 中的值一致："), P_GAP) + table([
        _prop_row("标题", " TITLE \\* MERGEFORMAT ", "文档级设置探针"),
        _prop_row("主题", " SUBJECT \\* MERGEFORMAT ", "兼容性测评"),
        _prop_row("作者", " AUTHOR \\* MERGEFORMAT ", "探针作者"),
        _prop_row("关键词", " KEYWORDS \\* MERGEFORMAT ", "探针; 文档属性"),
        _prop_row("单位", ' DOCPROPERTY  Company  \\* MERGEFORMAT ', "示例单位"),
        _prop_row("项目编号（自定义）", ' DOCPROPERTY  "项目编号"  \\* MERGEFORMAT ', "PRJ-2026-001"),
        _prop_row("页数上限（自定义）", ' DOCPROPERTY  "页数上限"  \\* MERGEFORMAT ', "12"),
        _prop_row("已审核（自定义）", ' DOCPROPERTY  "已审核"  \\* MERGEFORMAT ', "是"),
    ], [3000, 6000]) + para(""),
    "C17-04": "".join([
        para(run("本文档使用自定义主题“探针主题”：标题字体 Georgia + 黑体，正文字体 Verdana + 楷体，强调色为绿、紫、黄、青、橙、棕。"), P_GAP),
        para(run("主题标题字体 Heading Font 示例", THEME_MAJOR + '<w:sz w:val="32"/>'), P_GAP),
        para(run("主题正文字体 Body Font 示例", THEME_MINOR + '<w:sz w:val="24"/>'), P_GAP),
        "".join(para(run(f"强调文字颜色 {i}（{c}）", f'{THEME_MINOR}<w:b/><w:color w:val="{c}" w:themeColor="accent{i}"/>'))
                for i, c in enumerate(ACCENTS, start=1)),
        para(run("文字 2 浅色 40%（由主题色推导）", '<w:color w:val="7A9AA8" w:themeColor="text2" w:themeTint="99"/>'), P_GAP),
        para(run("超链接主题色", '<w:color w:val="0563C1" w:themeColor="hyperlink"/><w:u w:val="single"/>'), P_GAP),
    ]),
}

PARTS = {
    "docProps/core.xml": CORE.encode(),
    "docProps/app.xml": APP.encode(),
    "docProps/custom.xml": _custom_xml().encode(),
    "word/theme/theme1.xml": _theme_xml().encode(),
}

RELS = '<Relationship Id="rIdTheme" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>'

PACKAGE_RELS = (
    '<Relationship Id="rIdCore" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
    '<Relationship Id="rIdApp" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
    '<Relationship Id="rIdCustom" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/custom-properties" Target="docProps/custom.xml"/>'
)

CONTENT_TYPES = [
    ("/docProps/core.xml", "application/vnd.openxmlformats-package.core-properties+xml"),
    ("/docProps/app.xml", "application/vnd.openxmlformats-officedocument.extended-properties+xml"),
    ("/docProps/custom.xml", "application/vnd.openxmlformats-officedocument.custom-properties+xml"),
    ("/word/theme/theme1.xml", "application/vnd.openxmlformats-officedocument.theme+xml"),
]
