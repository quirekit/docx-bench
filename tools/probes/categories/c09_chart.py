"""C09 图表：每个探针一页两张图表，每张图表带缓存数据与嵌入工作簿，可在 Word 中“编辑数据”。"""
from __future__ import annotations

import io
import zipfile
from xml.sax.saxutils import escape

from drawingml import CM, drawing, graphic, inline
from ooxml import para

C_NS = ('xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" '
        'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
CHART_URI = "http://schemas.openxmlformats.org/drawingml/2006/chart"
PALETTE = ["4472C4", "ED7D31", "A5A5A5", "FFC000", "5B9BD5", "70AD47"]
QUARTERS = ["第一季度", "第二季度", "第三季度", "第四季度"]
CHART_W, CHART_H = 15 * CM, int(7.2 * CM)


def _col(i: int) -> str:
    """Return a worksheet column letter.

    @param i Zero-based column index (A..Z).
    @returns Column letter.
    """
    return chr(ord("A") + i)


def _xlsx(header: list[str], rows: list[list]) -> bytes:
    """Return a minimal workbook holding the chart data on Sheet1.

    @param header First row: category label then series names.
    @param rows Data rows: category (text or number) then values.
    @returns .xlsx bytes.
    """
    def cell_xml(ref: str, value) -> str:
        """Return one cell.

        @param ref Cell reference.
        @param value Text or number.
        @returns c XML.
        """
        if isinstance(value, str):
            return f'<c r="{ref}" t="inlineStr"><is><t>{escape(value)}</t></is></c>'
        return f'<c r="{ref}"><v>{value}</v></c>'

    sheet_rows = "".join(
        f'<row r="{r + 1}">' + "".join(cell_xml(f"{_col(c)}{r + 1}", v) for c, v in enumerate(vals)) + "</row>"
        for r, vals in enumerate([header] + rows))
    main = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Default Extension="xml" ContentType="application/xml"/>'
                   '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                   '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                   "</Types>")
        z.writestr("_rels/.rels",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   f'<Relationship Id="rId1" Type="{rel}/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        z.writestr("xl/workbook.xml",
                   f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="{main}" xmlns:r="{rel}">'
                   '<sheets><sheet name="Sheet1" sheetId="1" r:id="rId1"/></sheets></workbook>')
        z.writestr("xl/_rels/workbook.xml.rels",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   f'<Relationship Id="rId1" Type="{rel}/worksheet" Target="worksheets/sheet1.xml"/></Relationships>')
        z.writestr("xl/worksheets/sheet1.xml",
                   f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="{main}">'
                   f"<sheetData>{sheet_rows}</sheetData></worksheet>")
    return out.getvalue()


def _str_ref(ref: str, values: list[str]) -> str:
    """Return a string reference with cache.

    @param ref Worksheet formula.
    @param values Cached strings.
    @returns c:strRef XML.
    """
    pts = "".join(f'<c:pt idx="{i}"><c:v>{escape(v)}</c:v></c:pt>' for i, v in enumerate(values))
    return f'<c:strRef><c:f>{ref}</c:f><c:strCache><c:ptCount val="{len(values)}"/>{pts}</c:strCache></c:strRef>'


def _num_ref(ref: str, values: list[float], fmt: str = "General") -> str:
    """Return a numeric reference with cache.

    @param ref Worksheet formula.
    @param values Cached numbers.
    @param fmt Number format code.
    @returns c:numRef XML.
    """
    pts = "".join(f'<c:pt idx="{i}"><c:v>{v}</c:v></c:pt>' for i, v in enumerate(values))
    return (f'<c:numRef><c:f>{ref}</c:f><c:numCache><c:formatCode>{fmt}</c:formatCode>'
            f'<c:ptCount val="{len(values)}"/>{pts}</c:numCache></c:numRef>')


def _fill(rgb: str) -> str:
    """Return a solid shape fill.

    @param rgb Hex colour.
    @returns c:spPr XML.
    """
    return f'<c:spPr><a:solidFill><a:srgbClr val="{rgb}"/></a:solidFill><a:ln><a:noFill/></a:ln></c:spPr>'


def _stroke(rgb: str, width: int = 28575, dash: str = "") -> str:
    """Return a line-only shape style.

    @param rgb Hex colour.
    @param width Line width in EMU.
    @param dash Optional preset dash.
    @returns c:spPr XML.
    """
    d = f'<a:prstDash val="{dash}"/>' if dash else ""
    return f'<c:spPr><a:ln w="{width}" cap="rnd"><a:solidFill><a:srgbClr val="{rgb}"/></a:solidFill>{d}<a:round/></a:ln></c:spPr>'


def _marker(symbol: str, rgb: str) -> str:
    """Return a series marker.

    @param symbol Marker symbol (circle, square, diamond, triangle, none).
    @param rgb Hex colour.
    @returns c:marker XML.
    """
    if symbol == "none":
        return '<c:marker><c:symbol val="none"/></c:marker>'
    return (f'<c:marker><c:symbol val="{symbol}"/><c:size val="6"/><c:spPr><a:solidFill><a:srgbClr val="{rgb}"/>'
            f'</a:solidFill><a:ln w="9525"><a:solidFill><a:srgbClr val="{rgb}"/></a:solidFill></a:ln></c:spPr></c:marker>')


def _series_head(i: int, name: str) -> str:
    """Return the index, order and name of a series whose name sits in row 1.

    @param i Series index; data column is i + 1.
    @param name Series name.
    @returns Series head XML.
    """
    return f'<c:idx val="{i}"/><c:order val="{i}"/><c:tx>{_str_ref(f"Sheet1!${_col(i + 1)}$1", [name])}</c:tx>'


def _cat_val(i: int, cats: list[str], vals: list[float], fmt: str = "General") -> str:
    """Return category and value references of a series.

    @param i Series index; data column is i + 1.
    @param cats Category labels in column A.
    @param vals Values.
    @param fmt Number format code.
    @returns c:cat and c:val XML.
    """
    last = len(cats) + 1
    return (f'<c:cat>{_str_ref(f"Sheet1!$A$2:$A${last}", cats)}</c:cat>'
            f'<c:val>{_num_ref(f"Sheet1!${_col(i + 1)}$2:${_col(i + 1)}${last}", vals, fmt)}</c:val>')


GRID = '<c:majorGridlines><c:spPr><a:ln w="9525"><a:solidFill><a:srgbClr val="D9D9D9"/></a:solidFill></a:ln></c:spPr></c:majorGridlines>'
AXIS_LINE = '<c:spPr><a:ln w="9525"><a:solidFill><a:srgbClr val="BFBFBF"/></a:solidFill></a:ln></c:spPr>'


def _cat_ax(ax: int, cross: int, pos: str, delete: bool = False) -> str:
    """Return a category axis.

    @param ax Axis id.
    @param cross Crossing axis id.
    @param pos Axis position (b, l, t, r).
    @param delete Whether the axis is hidden.
    @returns c:catAx XML.
    """
    return (f'<c:catAx><c:axId val="{ax}"/><c:scaling><c:orientation val="minMax"/></c:scaling><c:delete val="{int(delete)}"/>'
            f'<c:axPos val="{pos}"/><c:numFmt formatCode="General" sourceLinked="1"/><c:majorTickMark val="none"/>'
            f'<c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/>{AXIS_LINE}<c:crossAx val="{cross}"/>'
            '<c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="100"/>'
            '<c:noMultiLvlLbl val="0"/></c:catAx>')


def _val_ax(ax: int, cross: int, pos: str, *, grid: bool = True, fmt: str = "General", crosses: str = "autoZero",
            between: str = "between", title: str = "") -> str:
    """Return a value axis.

    @param ax Axis id.
    @param cross Crossing axis id.
    @param pos Axis position (b, l, t, r).
    @param grid Whether to draw major gridlines.
    @param fmt Number format of tick labels.
    @param crosses Where the crossing axis crosses (autoZero, max).
    @param between Cross-between mode (between, midCat).
    @param title Axis title text.
    @returns c:valAx XML.
    """
    t = (f'<c:title><c:tx><c:rich><a:bodyPr rot="-5400000" vert="horz"/><a:lstStyle/><a:p><a:pPr><a:defRPr sz="900" b="0"/></a:pPr>'
         f'<a:r><a:rPr lang="zh-CN" altLang="en-US" sz="900" b="0"/><a:t>{title}</a:t></a:r></a:p></c:rich></c:tx>'
         '<c:overlay val="0"/></c:title>') if title else ""
    return (f'<c:valAx><c:axId val="{ax}"/><c:scaling><c:orientation val="minMax"/></c:scaling><c:delete val="0"/>'
            f'<c:axPos val="{pos}"/>{GRID if grid else ""}{t}<c:numFmt formatCode="{fmt}" sourceLinked="0"/>'
            '<c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/>'
            f'<c:spPr><a:ln><a:noFill/></a:ln></c:spPr><c:crossAx val="{cross}"/><c:crosses val="{crosses}"/>'
            f'<c:crossBetween val="{between}"/></c:valAx>')


def _chart_space(title: str, plot: str, legend: str = "b") -> bytes:
    """Return a chart part.

    @param title Chart title.
    @param plot Inner XML of c:plotArea after c:layout.
    @param legend Legend position, or empty for none.
    @returns chartN.xml bytes.
    """
    leg = f'<c:legend><c:legendPos val="{legend}"/><c:overlay val="0"/></c:legend>' if legend else ""
    xml = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><c:chartSpace {C_NS}><c:date1904 val="0"/>'
           '<c:lang val="zh-CN"/><c:roundedCorners val="0"/><c:chart><c:title><c:tx><c:rich><a:bodyPr/><a:lstStyle/>'
           '<a:p><a:pPr><a:defRPr sz="1400" b="0"/></a:pPr><a:r><a:rPr lang="zh-CN" altLang="en-US" sz="1400" b="0"/>'
           f'<a:t>{escape(title)}</a:t></a:r></a:p></c:rich></c:tx><c:overlay val="0"/></c:title>'
           f'<c:autoTitleDeleted val="0"/><c:plotArea><c:layout/>{plot}</c:plotArea>{leg}<c:plotVisOnly val="1"/>'
           '<c:dispBlanksAs val="gap"/></c:chart><c:spPr><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill>'
           '<a:ln w="9525"><a:solidFill><a:srgbClr val="D9D9D9"/></a:solidFill></a:ln></c:spPr>'
           '<c:txPr><a:bodyPr/><a:lstStyle/><a:p><a:pPr><a:defRPr sz="900"/></a:pPr><a:endParaRPr lang="zh-CN"/></a:p></c:txPr>'
           '<c:externalData r:id="rId1"><c:autoUpdate val="0"/></c:externalData></c:chartSpace>')
    return xml.encode()


def _bar(direction: str, grouping: str, series: dict[str, list[float]]) -> str:
    """Return a bar chart group on axes 1/2.

    @param direction col or bar.
    @param grouping clustered, stacked or percentStacked.
    @param series Series name to values over QUARTERS.
    @returns c:barChart XML.
    """
    sers = "".join(f'<c:ser>{_series_head(i, name)}{_fill(PALETTE[i])}<c:invertIfNegative val="0"/>{_cat_val(i, QUARTERS, vals)}</c:ser>'
                   for i, (name, vals) in enumerate(series.items()))
    overlap = "100" if grouping != "clustered" else "-27"
    return (f'<c:barChart><c:barDir val="{direction}"/><c:grouping val="{grouping}"/><c:varyColors val="0"/>{sers}'
            f'<c:gapWidth val="150"/><c:overlap val="{overlap}"/><c:axId val="1"/><c:axId val="2"/></c:barChart>')


def _pie(series: dict[str, float], hole: int | None) -> str:
    """Return a pie or doughnut chart group with category and percentage labels.

    @param series Category to value.
    @param hole Doughnut hole size in percent, or None for a pie.
    @returns c:pieChart or c:doughnutChart XML.
    """
    cats, vals = list(series), list(series.values())
    dpts = "".join(f'<c:dPt><c:idx val="{i}"/><c:bubble3D val="0"/><c:spPr><a:solidFill><a:srgbClr val="{PALETTE[i]}"/></a:solidFill>'
                   '<a:ln w="19050"><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill></a:ln></c:spPr></c:dPt>'
                   for i in range(len(cats)))
    labels = ('<c:dLbls><c:numFmt formatCode="0%" sourceLinked="0"/><c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>'
              '<c:showLegendKey val="0"/><c:showVal val="0"/><c:showCatName val="1"/><c:showSerName val="0"/>'
              '<c:showPercent val="1"/><c:showBubbleSize val="0"/><c:separator>：</c:separator><c:showLeaderLines val="1"/></c:dLbls>')
    ser = f'<c:ser>{_series_head(0, "占比")}{dpts}{labels}{_cat_val(0, cats, vals)}</c:ser>'
    if hole is None:
        return f'<c:pieChart><c:varyColors val="1"/>{ser}<c:firstSliceAng val="0"/></c:pieChart>'
    return f'<c:doughnutChart><c:varyColors val="1"/>{ser}<c:firstSliceAng val="0"/><c:holeSize val="{hole}"/></c:doughnutChart>'


def _line_ser(i: int, name: str, cats: list[str], vals: list[float], rgb: str, marker: str, fmt: str = "General",
              dash: str = "") -> str:
    """Return a line series.

    @param i Series index.
    @param name Series name.
    @param cats Categories.
    @param vals Values.
    @param rgb Line colour.
    @param marker Marker symbol.
    @param fmt Number format code.
    @param dash Optional preset dash.
    @returns c:ser XML.
    """
    return (f'<c:ser>{_series_head(i, name)}{_stroke(rgb, dash=dash)}{_marker(marker, rgb)}{_cat_val(i, cats, vals, fmt)}'
            '<c:smooth val="0"/></c:ser>')


def _scatter_ser(i: int, name: str, xs: list[float], ys: list[float], rgb: str, smooth: bool) -> str:
    """Return a scatter series whose X values are column A.

    @param i Series index; Y column is i + 1.
    @param name Series name.
    @param xs X values.
    @param ys Y values.
    @param rgb Colour.
    @param smooth Whether to draw a smoothed line without markers; otherwise markers only.
    @returns c:ser XML.
    """
    last = len(xs) + 1
    look = (_stroke(rgb, 22225) + _marker("none", rgb)) if smooth else ('<c:spPr><a:ln w="25400"><a:noFill/></a:ln></c:spPr>'
                                                                        + _marker("circle", rgb))
    return (f'<c:ser>{_series_head(i, name)}{look}<c:xVal>{_num_ref(f"Sheet1!$A$2:$A${last}", xs)}</c:xVal>'
            f'<c:yVal>{_num_ref(f"Sheet1!${_col(i + 1)}$2:${_col(i + 1)}${last}", ys)}</c:yVal>'
            f'<c:smooth val="{int(smooth)}"/></c:ser>')


def _quarter_rows(series: dict[str, list[float]]) -> tuple[list[str], list[list]]:
    """Return worksheet rows for quarterly series.

    @param series Series name to values.
    @returns (header, rows).
    """
    return [""] + list(series), [[q] + [vals[i] for vals in series.values()] for i, q in enumerate(QUARTERS)]


SALES = {"华东": [120, 135, 150, 170], "华南": [95, 110, 102, 128], "华北": [80, 92, 105, 99]}
SHARE = {"产品甲": 42, "产品乙": 26, "产品丙": 18, "产品丁": 14}
MONTHS = ["1月", "2月", "3月", "4月", "5月", "6月"]
VISITS = {"访问量": [320, 410, 380, 520, 610, 580], "注册量": [45, 62, 51, 80, 96, 90]}
COMBO = {"销售额（万元）": [120, 135, 150, 170], "同比增长率": [0.08, 0.12, 0.10, 0.15]}
SCATTER_X = [1.0, 1.8, 2.5, 3.1, 3.9, 4.6, 5.2, 6.0, 6.8, 7.5]
SCATTER_Y = [2.1, 3.0, 3.4, 4.8, 5.1, 6.3, 6.6, 7.9, 8.2, 9.6]
FIT_Y = [round(0.98 * x + 1.4, 2) for x in SCATTER_X]


def _charts() -> list[tuple[str, bytes, bytes]]:
    """Return every chart as (description, chart XML, workbook).

    @returns Chart list in document order.
    """
    out = []
    out.append(("簇状柱形图：三个地区四个季度，蓝、橙、灰三色并列。",
                _chart_space("各地区季度销售额（万元）", _bar("col", "clustered", SALES) + _cat_ax(1, 2, "b") + _val_ax(2, 1, "l")),
                _xlsx(*_quarter_rows(SALES))))
    out.append(("堆积条形图：同一数据横向堆积，季度在纵轴，第一季度在最下方。",
                _chart_space("季度销售额构成（万元）", _bar("bar", "stacked", SALES) + _cat_ax(1, 2, "l") + _val_ax(2, 1, "b")),
                _xlsx(*_quarter_rows(SALES))))
    line_plot = ('<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/>'
                 + _line_ser(0, "访问量", MONTHS, VISITS["访问量"], PALETTE[0], "circle")
                 + _line_ser(1, "注册量", MONTHS, VISITS["注册量"], PALETTE[1], "square", dash="dash")
                 + '<c:marker val="1"/><c:axId val="1"/><c:axId val="2"/></c:lineChart>'
                 + _cat_ax(1, 2, "b") + _val_ax(2, 1, "l"))
    out.append(("带数据标记的折线图：访问量为蓝色实线圆点，注册量为橙色虚线方块。",
                _chart_space("上半年访问与注册", line_plot),
                _xlsx([""] + list(VISITS), [[m] + [v[i] for v in VISITS.values()] for i, m in enumerate(MONTHS)])))
    names = list(COMBO)
    combo_plot = ('<c:barChart><c:barDir val="col"/><c:grouping val="clustered"/><c:varyColors val="0"/>'
                  f'<c:ser>{_series_head(0, names[0])}{_fill(PALETTE[0])}<c:invertIfNegative val="0"/>'
                  f'{_cat_val(0, QUARTERS, COMBO[names[0]])}</c:ser><c:gapWidth val="150"/><c:axId val="1"/><c:axId val="2"/></c:barChart>'
                  '<c:lineChart><c:grouping val="standard"/><c:varyColors val="0"/>'
                  + _line_ser(1, names[1], QUARTERS, COMBO[names[1]], PALETTE[1], "diamond", "0%")
                  + '<c:marker val="1"/><c:axId val="3"/><c:axId val="4"/></c:lineChart>'
                  + _cat_ax(1, 2, "b") + _val_ax(2, 1, "l", title="销售额（万元）")
                  + _cat_ax(3, 4, "b", delete=True) + _val_ax(4, 3, "r", grid=False, fmt="0%", crosses="max", title="增长率"))
    out.append(("组合图：销售额为柱形（左轴），增长率为折线（右侧次坐标轴，百分比）。",
                _chart_space("销售额与增长率", combo_plot), _xlsx(*_quarter_rows(COMBO))))
    share_rows = ([[k, v] for k, v in SHARE.items()])
    out.append(("饼图：四个扇区，标签为“类别：百分比”，第一扇区从 12 点方向开始。",
                _chart_space("产品销售占比", _pie(SHARE, None), "r"), _xlsx(["", "占比"], share_rows)))
    out.append(("圆环图：同一数据，内孔为 50%。",
                _chart_space("产品销售占比（圆环）", _pie(SHARE, 50), "r"), _xlsx(["", "占比"], share_rows)))
    scatter_plot = ('<c:scatterChart><c:scatterStyle val="lineMarker"/><c:varyColors val="0"/>'
                    + _scatter_ser(0, "观测值", SCATTER_X, SCATTER_Y, PALETTE[0], False)
                    + _scatter_ser(1, "拟合线", SCATTER_X, FIT_Y, PALETTE[1], True)
                    + '<c:axId val="1"/><c:axId val="2"/></c:scatterChart>'
                    + _val_ax(1, 2, "b", grid=False, between="midCat")
                    + _val_ax(2, 1, "l", between="midCat"))
    out.append(("散点图：十个蓝色圆点观测值，橙色平滑拟合线；横轴、纵轴均为数值轴。",
                _chart_space("投入与产出", scatter_plot),
                _xlsx(["投入", "观测值", "拟合线"], [[x, y, f] for x, y, f in zip(SCATTER_X, SCATTER_Y, FIT_Y)])))
    return out


CHARTS = _charts()


def _chart_block(n: int) -> str:
    """Return the description and the inline chart for chart n.

    @param n One-based chart number.
    @returns Block XML.
    """
    frame = graphic(CHART_URI, f'<c:chart xmlns:c="{CHART_URI}" r:id="rIdChart{n}"/>')
    return (para(CHARTS[n - 1][0])
            + para(drawing(inline(frame, CHART_W, CHART_H, f"图表 {n}", lock_aspect=False)),
                   '<w:spacing w:after="240"/><w:jc w:val="center"/>'))


PROBES = {
    "C09-01": _chart_block(1) + _chart_block(2),
    "C09-02": _chart_block(3) + _chart_block(4),
    "C09-03": _chart_block(5) + _chart_block(6),
    "C09-04": _chart_block(7) + para("编辑要点：右键图表选择“编辑数据”，修改工作簿中的数值后图表应随之更新。"),
}

PARTS: dict[str, bytes] = {}
RELS = ""
CONTENT_TYPES: list[tuple[str, str]] = []
for _n, (_, _chart, _book) in enumerate(CHARTS, start=1):
    PARTS[f"word/charts/chart{_n}.xml"] = _chart
    PARTS[f"word/charts/_rels/chart{_n}.xml.rels"] = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/package" '
        f'Target="../embeddings/Microsoft_Excel_Worksheet{_n}.xlsx"/></Relationships>').encode()
    PARTS[f"word/embeddings/Microsoft_Excel_Worksheet{_n}.xlsx"] = _book
    RELS += (f'<Relationship Id="rIdChart{_n}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/chart" '
             f'Target="charts/chart{_n}.xml"/>')
    CONTENT_TYPES += [
        (f"/word/charts/chart{_n}.xml", "application/vnd.openxmlformats-officedocument.drawingml.chart+xml"),
        (f"/word/embeddings/Microsoft_Excel_Worksheet{_n}.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"),
    ]
