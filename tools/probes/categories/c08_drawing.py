"""C08 图片与绘图：每个探针一页，图片由 drawingml 现场生成。"""
from drawingml import (CM, URI_PIC, URI_WPC, URI_WPG, URI_WPS, anchor, body_pr, color_png, disc_png, drawing, graphic,
                       image_rel, inline, line, pic, picture_run, position, prst, solid, wsp, xfrm)
from helpers import cell, table
from ooxml import para, run

SMARTART = True
"""Whether C08-09 carries a generated SmartArt; False writes a manual-insertion note instead."""

PROSE = ("排版引擎需要在图片周围重新安排每一行文字，行的起止位置取决于环绕方式与对象的外框。"
         "这段文字用于观察换行位置、行间距以及文字与图片之间的距离是否与原文档一致。")


def _fill(chars: int) -> str:
    """Return filler prose of roughly the requested length.

    @param chars Approximate number of characters.
    @returns Filler text.
    """
    return (PROSE * (chars // len(PROSE) + 1))[:chars]


def _sect(cols: int = 1, continuous: bool = True) -> str:
    """Return A4 section properties.

    @param cols Number of equal columns.
    @param continuous Whether the section starts on the same page.
    @returns w:sectPr XML.
    """
    kind = '<w:type w:val="continuous"/>' if continuous else ""
    col = f'<w:cols w:num="{cols}" w:space="425"/>' if cols > 1 else '<w:cols w:space="425"/>'
    return (f'<w:sectPr>{kind}<w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" '
            f'w:left="1440" w:header="851" w:footer="992" w:gutter="0"/>{col}<w:docGrid w:type="lines" w:linePitch="312"/></w:sectPr>')


def _small(text: str, center: bool = True, rgb: str = "000000", size: int = 18, bold: bool = False) -> str:
    """Return a paragraph for text inside shapes and table cells.

    @param text Paragraph text.
    @param center Whether to centre the paragraph.
    @param rgb Text colour.
    @param size Half-point font size.
    @param bold Whether the text is bold.
    @returns Paragraph XML.
    """
    rpr = ("<w:b/>" if bold else "") + f'<w:color w:val="{rgb}"/><w:sz w:val="{size}"/><w:szCs w:val="{size}"/>'
    ppr = '<w:spacing w:after="0"/>' + ('<w:jc w:val="center"/>' if center else "")
    return para(run(text, rpr), ppr)


def _shape_run(geom: str, cx: int, cy: int, label: str = "", fill: str = "", ln: str = "", rgb: str = "FFFFFF",
               **kw) -> str:
    """Return an inline Word shape run.

    @param geom Geometry XML.
    @param cx Width.
    @param cy Height.
    @param label Text inside the shape.
    @param fill Fill XML.
    @param ln Outline XML.
    @param rgb Label colour.
    @param kw Options forwarded to wsp().
    @returns w:r XML.
    """
    text = _small(label, rgb=rgb) if label else ""
    shape = wsp(geom, cx, cy, fill=fill, ln=ln, text=text, **kw)
    return drawing(inline(graphic(URI_WPS, shape), cx, cy, "形状", lock_aspect=False), "wps")


def _box_anchor(label: str, h: tuple, v: tuple, rgb: str) -> str:
    """Return a floating labelled text box run used by the positioning probe.

    @param label Box text.
    @param h Horizontal position.
    @param v Vertical position.
    @param rgb Fill colour.
    @returns w:r XML.
    """
    cx, cy = int(4.6 * CM), int(1.3 * CM)
    shape = wsp(prst("rect"), cx, cy, fill=solid(rgb), ln=line("404040", 0.75), text=_small(label, size=17), text_box=True)
    return drawing(anchor(graphic(URI_WPS, shape), cx, cy, "文本框", h, v, "square", lock_aspect=False), "wps")


IMG_W, IMG_H = int(3.2 * CM), int(2.4 * CM)
DISC = int(2.7 * CM)

GRAD = ('<a:gradFill rotWithShape="1"><a:gsLst><a:gs pos="0"><a:srgbClr val="9DC3E6"/></a:gs>'
        '<a:gs pos="100000"><a:srgbClr val="1F4E79"/></a:gs></a:gsLst><a:lin ang="5400000" scaled="0"/></a:gradFill>')
PATT = ('<a:pattFill prst="dkDnDiag"><a:fgClr><a:srgbClr val="C00000"/></a:fgClr>'
        '<a:bgClr><a:srgbClr val="FFFFFF"/></a:bgClr></a:pattFill>')
SHADOW = ('<a:effectLst><a:outerShdw blurRad="50800" dist="38100" dir="2700000" algn="tl" rotWithShape="0">'
          '<a:srgbClr val="000000"><a:alpha val="40000"/></a:srgbClr></a:outerShdw></a:effectLst>')


def _wrap_block(label: str, kind: str, h: tuple, v: tuple, disc: bool = False, behind: bool = False) -> str:
    """Return one paragraph whose anchored picture uses the given wrapping.

    @param label Wrapping name shown at the start of the paragraph.
    @param kind Wrap kind passed to anchor().
    @param h Horizontal position.
    @param v Vertical position.
    @param disc Whether to use the transparent disc picture.
    @param behind Whether the picture sits behind the text.
    @returns Paragraph XML.
    """
    rel, cx, cy = ("rIdImg4", DISC, DISC) if disc else ("rIdImg1", IMG_W, IMG_H)
    pic_xml = graphic(URI_PIC, pic(rel, cx, cy, label))
    obj = drawing(anchor(pic_xml, cx, cy, label, h, v, kind, behind))
    return para(obj + run(f"【{label}】", "<w:b/>") + run(_fill(150)), '<w:spacing w:after="160"/>')


def _custom(path: str, w: int = 100, h: int = 100) -> str:
    """Return a custom geometry with one path.

    @param path Path commands XML.
    @param w Path coordinate width.
    @param h Path coordinate height.
    @returns a:custGeom XML.
    """
    return (f'<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="l" t="t" r="r" b="b"/>'
            f'<a:pathLst><a:path w="{w}" h="{h}">{path}</a:path></a:pathLst></a:custGeom>')


def _pt(x: int, y: int) -> str:
    """Return a path point.

    @param x X in path coordinates.
    @param y Y in path coordinates.
    @returns a:pt XML.
    """
    return f'<a:pt x="{x}" y="{y}"/>'


ARROW = '<a:tailEnd type="triangle" w="med" len="med"/>'


def _group() -> str:
    """Return a group of a rectangle, an ellipse, a picture and a nested group.

    @returns wpg:wgp XML.
    """
    gw, gh = 12 * CM, int(4.5 * CM)
    nested = (f'<wpg:grpSp><wpg:cNvGrpSpPr/><wpg:grpSpPr>{xfrm(int(7.5 * CM), int(1.5 * CM), 0, 3 * CM, child=(0, 3 * CM, int(7.5 * CM), int(1.5 * CM)))}'
              f'</wpg:grpSpPr>'
              + wsp(prst("rightArrow"), 5 * CM, int(1.5 * CM), fill=solid("70AD47"), ln=line("375623"),
                    text=_small("嵌套组合", rgb="FFFFFF"), child_xy=(0, 3 * CM), name="右箭头")
              + wsp(prst("star5"), int(1.5 * CM), int(1.5 * CM), fill=solid("FFC000"), ln=line("7F6000"),
                    child_xy=(6 * CM, 3 * CM), name="五角星")
              + "</wpg:grpSp>")
    return (f'<wpg:wgp><wpg:cNvGrpSpPr/><wpg:grpSpPr>{xfrm(gw, gh, child=(0, 0, gw, gh))}</wpg:grpSpPr>'
            + wsp(prst("rect"), 4 * CM, int(2.5 * CM), fill=solid("4472C4"), ln=line("2F5597"),
                  text=_small("组内矩形", rgb="FFFFFF"), child_xy=(0, 0), name="矩形")
            + wsp(prst("ellipse"), int(3.5 * CM), int(2.5 * CM), fill=solid("ED7D31"), ln=line("843C0C"),
                  text=_small("组内椭圆", rgb="FFFFFF"), child_xy=(int(4.5 * CM), 0), name="椭圆")
            + pic("rIdImg2", int(3.5 * CM), int(2.625 * CM), "组内图片", child_xy=(int(8.5 * CM), 0))
            + nested + "</wpg:wgp>")


def _canvas() -> str:
    """Return a drawing canvas with three shapes, two connectors and a picture.

    @returns wpc:wpc XML.
    """
    sw, sh, y = int(3.2 * CM), 2 * CM, int(1.2 * CM)
    xs = [int(0.6 * CM), int(5.4 * CM), int(10.2 * CM)]
    shapes = "".join(
        wsp(prst(g), sw, sh, fill=solid(c), ln=line("404040"), text=_small(t, rgb="FFFFFF"), child_xy=(x, y), name=t)
        for g, c, t, x in [("flowChartTerminator", "5B9BD5", "开始", xs[0]), ("flowChartProcess", "70AD47", "处理", xs[1]),
                           ("flowChartTerminator", "C55A11", "结束", xs[2])])
    gap = xs[1] - xs[0] - sw
    links = "".join(
        wsp(prst("straightConnector1"), gap, 0, ln=line("404040", 1.5, ARROW), connector="", child_xy=(x + sw, y + sh // 2),
            name="直接箭头连接符", body="<wps:bodyPr/>")
        for x in xs[:2])
    photo = pic("rIdImg3", int(2.4 * CM), int(1.8 * CM), "画布内图片", child_xy=(int(5.8 * CM), int(3.6 * CM)))
    return (f'<wpc:wpc><wpc:bg>{solid("F2F2F2")}</wpc:bg><wpc:whole>{line("7F7F7F", 0.75)}</wpc:whole>'
            f'{shapes}{links}{photo}</wpc:wpc>')


DGM_NS = 'xmlns:dgm="http://schemas.openxmlformats.org/drawingml/2006/diagram" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
DGM_LAYOUT = "urn:microsoft.com/office/officeart/2005/8/layout/default"
DGM_ITEMS = ["需求", "设计", "实现"]
DGM_W, DGM_H = 15 * CM, 4 * CM


def _guid(n: int) -> str:
    """Return a deterministic SmartArt model id.

    @param n Sequence number.
    @returns Braced GUID string.
    """
    return f"{{5A0B6C1E-0000-4000-8000-{n:012X}}}"


def _dgm_text(text: str = "") -> str:
    """Return a SmartArt point text body.

    @param text Point text; empty writes only an end paragraph mark.
    @returns dgm:t XML.
    """
    inner = f'<a:r><a:rPr lang="zh-CN" altLang="en-US"/><a:t>{text}</a:t></a:r>' if text else '<a:endParaRPr lang="zh-CN" altLang="en-US"/>'
    return f"<dgm:t><a:bodyPr/><a:lstStyle/><a:p>{inner}</a:p></dgm:t>"


def _node_boxes() -> list[tuple[int, int, int, int]]:
    """Return the default list layout's node rectangles for the frame size.

    @returns (x, y, cx, cy) of each node.
    """
    n = len(DGM_ITEMS)
    w = int(DGM_W / (n + 0.1 * (n - 1)))
    h = int(w * 0.6)
    return [(int(i * w * 1.1), (DGM_H - h) // 2, w, h) for i in range(n)]


def _smartart_parts() -> dict[str, bytes]:
    """Return the five SmartArt parts of a basic block list with three nodes.

    @returns Package parts keyed by zip path.
    """
    doc, pres_doc = _guid(1), _guid(2)
    pts = [f'<dgm:pt modelId="{doc}" type="doc"><dgm:prSet loTypeId="{DGM_LAYOUT}" loCatId="list" '
           'qsTypeId="urn:microsoft.com/office/officeart/2005/8/quickstyle/simple1" qsCatId="simple" '
           'csTypeId="urn:microsoft.com/office/officeart/2005/8/colors/accent1_2" csCatId="accent1" phldr="1"/>'
           f'<dgm:spPr/>{_dgm_text()}</dgm:pt>']
    cxns = [f'<dgm:cxn modelId="{_guid(3)}" type="presParOf" srcId="{doc}" destId="{pres_doc}" srcOrd="0" destOrd="0" presId="{DGM_LAYOUT}"/>']
    pres = [f'<dgm:pt modelId="{pres_doc}" type="pres"><dgm:prSet presAssocID="{doc}" presName="diagram" presStyleCnt="0">'
            '<dgm:presLayoutVars><dgm:dir/><dgm:resizeHandles val="exact"/></dgm:presLayoutVars></dgm:prSet><dgm:spPr/></dgm:pt>']
    order = 0
    n = len(DGM_ITEMS)
    for i, text in enumerate(DGM_ITEMS):
        base = 16 * (i + 1)
        node, par_t, sib_t, cxn, p_node, p_sib = (_guid(base + k) for k in range(6))
        pts.append(f'<dgm:pt modelId="{node}"><dgm:prSet phldrT="[文本]"/><dgm:spPr/>{_dgm_text(text)}</dgm:pt>')
        pts.append(f'<dgm:pt modelId="{par_t}" type="parTrans" cxnId="{cxn}"><dgm:prSet/><dgm:spPr/>{_dgm_text()}</dgm:pt>')
        pts.append(f'<dgm:pt modelId="{sib_t}" type="sibTrans" cxnId="{cxn}"><dgm:prSet/><dgm:spPr/>{_dgm_text()}</dgm:pt>')
        cxns.append(f'<dgm:cxn modelId="{cxn}" srcId="{doc}" destId="{node}" srcOrd="{i}" destOrd="0" '
                    f'parTransId="{par_t}" sibTransId="{sib_t}"/>')
        pres.append(f'<dgm:pt modelId="{p_node}" type="pres"><dgm:prSet presAssocID="{node}" presName="node" '
                    f'presStyleLbl="node1" presStyleIdx="{i}" presStyleCnt="{n}"><dgm:presLayoutVars>'
                    '<dgm:bulletEnabled val="1"/></dgm:presLayoutVars></dgm:prSet><dgm:spPr/></dgm:pt>')
        cxns.append(f'<dgm:cxn modelId="{_guid(base + 6)}" type="presOf" srcId="{node}" destId="{p_node}" srcOrd="0" destOrd="0" presId="{DGM_LAYOUT}"/>')
        cxns.append(f'<dgm:cxn modelId="{_guid(base + 7)}" type="presParOf" srcId="{pres_doc}" destId="{p_node}" srcOrd="{order}" destOrd="0" presId="{DGM_LAYOUT}"/>')
        order += 1
        if i < n - 1:
            pres.append(f'<dgm:pt modelId="{p_sib}" type="pres"><dgm:prSet presAssocID="{sib_t}" presName="sibTrans" presStyleCnt="0"/><dgm:spPr/></dgm:pt>')
            cxns.append(f'<dgm:cxn modelId="{_guid(base + 8)}" type="presParOf" srcId="{pres_doc}" destId="{p_sib}" srcOrd="{order}" destOrd="0" presId="{DGM_LAYOUT}"/>')
            order += 1
    data = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><dgm:dataModel {DGM_NS}><dgm:ptLst>{"".join(pts + pres)}'
            f'</dgm:ptLst><dgm:cxnLst>{"".join(cxns)}</dgm:cxnLst><dgm:bg/><dgm:whole/><dgm:extLst>'
            '<a:ext uri="http://schemas.microsoft.com/office/drawing/2008/diagram"><dsp:dataModelExt '
            'xmlns:dsp="http://schemas.microsoft.com/office/drawing/2008/diagram" relId="rIdDgmDrawing" '
            'minVer="http://schemas.openxmlformats.org/drawingml/2006/diagram"/></a:ext></dgm:extLst></dgm:dataModel>')
    snake = lambda d: (f'<dgm:alg type="snake"><dgm:param type="grDir" val="{d}"/><dgm:param type="flowDir" val="row"/>'
                       '<dgm:param type="contDir" val="sameDir"/><dgm:param type="off" val="ctr"/></dgm:alg>')
    marg = "".join(f'<dgm:constr type="{m}Marg" refType="primFontSz" fact="0.3"/>' for m in "tblr")
    layout = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><dgm:layoutDef {DGM_NS} '
              f'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" uniqueId="{DGM_LAYOUT}">'
              '<dgm:title val=""/><dgm:desc val=""/><dgm:catLst><dgm:cat type="list" pri="400"/></dgm:catLst>'
              '<dgm:layoutNode name="diagram"><dgm:varLst><dgm:dir/><dgm:resizeHandles val="exact"/></dgm:varLst>'
              f'<dgm:choose name="Name0"><dgm:if name="Name1" func="var" arg="dir" op="equ" val="norm">{snake("tL")}</dgm:if>'
              f'<dgm:else name="Name2">{snake("tR")}</dgm:else></dgm:choose>'
              '<dgm:shape r:blip=""><dgm:adjLst/></dgm:shape><dgm:presOf/><dgm:constrLst>'
              '<dgm:constr type="w" for="ch" forName="node" refType="w"/>'
              '<dgm:constr type="h" for="ch" forName="node" refType="w" refFor="ch" refForName="node" fact="0.6"/>'
              '<dgm:constr type="w" for="ch" forName="sibTrans" refType="w" refFor="ch" refForName="node" fact="0.1"/>'
              '<dgm:constr type="sp" refType="w" refFor="ch" refForName="sibTrans"/>'
              '<dgm:constr type="primFontSz" for="ch" forName="node" op="equ" val="65"/></dgm:constrLst><dgm:ruleLst/>'
              '<dgm:forEach name="Name3" axis="ch" ptType="node"><dgm:layoutNode name="node"><dgm:varLst>'
              '<dgm:bulletEnabled val="1"/></dgm:varLst><dgm:alg type="tx"/><dgm:shape type="rect" r:blip=""><dgm:adjLst/>'
              f'</dgm:shape><dgm:presOf axis="desOrSelf" ptType="node"/><dgm:constrLst>{marg}</dgm:constrLst>'
              '<dgm:ruleLst><dgm:rule type="primFontSz" val="5" fact="NaN" max="NaN"/></dgm:ruleLst></dgm:layoutNode>'
              '<dgm:forEach name="Name4" axis="followSib" ptType="sibTrans" cnt="1"><dgm:layoutNode name="sibTrans">'
              '<dgm:alg type="sp"/><dgm:shape r:blip=""><dgm:adjLst/></dgm:shape><dgm:presOf/><dgm:constrLst/><dgm:ruleLst/>'
              '</dgm:layoutNode></dgm:forEach></dgm:forEach></dgm:layoutNode></dgm:layoutDef>')
    scene = '<dgm:scene3d><a:camera prst="orthographicFront"/><a:lightRig rig="threePt" dir="t"/></dgm:scene3d>'
    zero = '<a:scrgbClr r="0" g="0" b="0"/>'
    style = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><dgm:styleDef {DGM_NS} '
             'uniqueId="urn:microsoft.com/office/officeart/2005/8/quickstyle/simple1"><dgm:title val=""/><dgm:desc val=""/>'
             f'<dgm:catLst><dgm:cat type="simple" pri="10100"/></dgm:catLst>{scene}'
             f'<dgm:styleLbl name="node1">{scene}<dgm:sp3d/><dgm:txPr/><dgm:style><a:lnRef idx="2">{zero}</a:lnRef>'
             f'<a:fillRef idx="1">{zero}</a:fillRef><a:effectRef idx="0">{zero}</a:effectRef>'
             '<a:fontRef idx="minor"><a:schemeClr val="lt1"/></a:fontRef></dgm:style></dgm:styleLbl></dgm:styleDef>')
    colors = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><dgm:colorsDef {DGM_NS} '
              'uniqueId="urn:microsoft.com/office/officeart/2005/8/colors/accent1_2"><dgm:title val=""/><dgm:desc val=""/>'
              '<dgm:catLst><dgm:cat type="accent1" pri="11200"/></dgm:catLst><dgm:styleLbl name="node1">'
              '<dgm:fillClrLst meth="repeat"><a:schemeClr val="accent1"/></dgm:fillClrLst>'
              '<dgm:linClrLst meth="repeat"><a:schemeClr val="lt1"/></dgm:linClrLst><dgm:effectClrLst/><dgm:txLinClrLst/>'
              '<dgm:txFillClrLst meth="repeat"><a:schemeClr val="lt1"/></dgm:txFillClrLst><dgm:txEffectClrLst/>'
              '</dgm:styleLbl></dgm:colorsDef>')
    sps = ""
    for i, ((x, y, cx, cy), text) in enumerate(zip(_node_boxes(), DGM_ITEMS)):
        box = f'<a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/>'
        sps += (f'<dsp:sp modelId="{_guid(16 * (i + 1) + 4)}"><dsp:nvSpPr><dsp:cNvPr id="0" name=""/><dsp:cNvSpPr/></dsp:nvSpPr>'
                f'<dsp:spPr><a:xfrm>{box}</a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>{solid("4472C4")}'
                f'<a:ln w="12700">{solid("FFFFFF")}</a:ln></dsp:spPr><dsp:txBody><a:bodyPr spcFirstLastPara="0" vert="horz" '
                'wrap="square" lIns="64770" tIns="64770" rIns="64770" bIns="64770" numCol="1" spcCol="1270" anchor="ctr" '
                'anchorCtr="0"><a:noAutofit/></a:bodyPr><a:lstStyle/><a:p><a:pPr marL="0" lvl="0" indent="0" algn="ctr">'
                '<a:lnSpc><a:spcPct val="90000"/></a:lnSpc></a:pPr><a:r><a:rPr lang="zh-CN" altLang="en-US" sz="2400" kern="1200">'
                f'{solid("FFFFFF")}</a:rPr><a:t>{text}</a:t></a:r></a:p></dsp:txBody><dsp:txXfrm>{box}</dsp:txXfrm></dsp:sp>')
    drawing_part = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><dsp:drawing '
                    'xmlns:dgm="http://schemas.openxmlformats.org/drawingml/2006/diagram" '
                    'xmlns:dsp="http://schemas.microsoft.com/office/drawing/2008/diagram" '
                    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><dsp:spTree><dsp:nvGrpSpPr>'
                    f'<dsp:cNvPr id="0" name=""/><dsp:cNvGrpSpPr/></dsp:nvGrpSpPr><dsp:grpSpPr/>{sps}</dsp:spTree></dsp:drawing>')
    return {"word/diagrams/data1.xml": data.encode(), "word/diagrams/layout1.xml": layout.encode(),
            "word/diagrams/quickStyle1.xml": style.encode(), "word/diagrams/colors1.xml": colors.encode(),
            "word/diagrams/drawing1.xml": drawing_part.encode()}


def _smartart() -> str:
    """Return the SmartArt probe body.

    @returns Block XML.
    """
    if not SMARTART:
        return para("本探针需手工在 Word 中插入：插入 → SmartArt → 列表 → 基本块列表，三项依次为“需求、设计、实现”。")
    frame = graphic("http://schemas.openxmlformats.org/drawingml/2006/diagram",
                    '<dgm:relIds xmlns:dgm="http://schemas.openxmlformats.org/drawingml/2006/diagram" '
                    'r:dm="rIdDgmData" r:lo="rIdDgmLayout" r:qs="rIdDgmStyle" r:cs="rIdDgmColors"/>')
    return (para("下方是“基本块列表”布局的 SmartArt，三个蓝色块依次为需求、设计、实现，块间等距，文字白色居中。")
            + para(drawing(inline(frame, DGM_W, DGM_H, "图示", lock_aspect=False)), '<w:jc w:val="center"/>')
            + para("编辑要点：在 SmartArt 文本窗格中新增一项，三块应等宽缩小为四块。"))


def _wordart_run(text: str, warp: str, cx: int, cy: int, fill: str, size: int) -> str:
    """Return an inline WordArt shape run.

    @param text WordArt text.
    @param warp Preset text warp, or textNoShape.
    @param cx Width.
    @param cy Height.
    @param fill Inner XML of w14:textFill.
    @param size Half-point font size.
    @returns w:r XML.
    """
    rpr = (f'<w:rFonts w:ascii="Arial Black" w:eastAsia="黑体" w:hAnsi="Arial Black"/><w:b/><w:color w:val="C00000"/>'
           f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>'
           '<w14:shadow w14:blurRad="38100" w14:dist="19050" w14:dir="2700000" w14:sx="100000" w14:sy="100000" '
           'w14:kx="0" w14:ky="0" w14:algn="tl"><w14:srgbClr w14:val="000000"><w14:alpha w14:val="60000"/></w14:srgbClr></w14:shadow>'
           '<w14:textOutline w14:w="9525" w14:cap="flat" w14:cmpd="sng" w14:algn="ctr"><w14:solidFill>'
           '<w14:srgbClr w14:val="404040"/></w14:solidFill><w14:prstDash w14:val="solid"/><w14:round/></w14:textOutline>'
           f'<w14:textFill>{fill}</w14:textFill>')
    text_xml = para(run(text, rpr), '<w:spacing w:after="0"/><w:jc w:val="center"/>')
    body = body_pr("ctr", "none", f'<a:prstTxWarp prst="{warp}"><a:avLst/></a:prstTxWarp><a:noAutofit/>', ' fromWordArt="1"')
    shape = wsp(prst("rect"), cx, cy, fill="<a:noFill/>", ln="<a:ln><a:noFill/></a:ln>", text=text_xml, text_box=True, body=body)
    return drawing(inline(graphic(URI_WPS, shape), cx, cy, "艺术字", lock_aspect=False), "wps")


GRAD_TEXT = ('<w14:gradFill><w14:gsLst><w14:gs w14:pos="0"><w14:srgbClr w14:val="FFC000"/></w14:gs>'
             '<w14:gs w14:pos="100000"><w14:srgbClr w14:val="C00000"/></w14:gs></w14:gsLst>'
             '<w14:lin w14:ang="5400000" w14:scaled="0"/></w14:gradFill>')
SOLID_TEXT = '<w14:solidFill><w14:srgbClr w14:val="2E75B6"/></w14:solidFill>'


def _vml() -> str:
    """Return the legacy VML shapes probe body.

    @returns Block XML.
    """
    box = ('<w:r><w:pict><v:rect id="_x0000_s1026" style="width:150pt;height:54pt" fillcolor="#deebf7" '
           'strokecolor="#1f4e79" strokeweight="1.5pt"><v:textbox><w:txbxContent>'
           + _small("VML 矩形文本框", size=21) + "</w:txbxContent></v:textbox></v:rect></w:pict></w:r>")
    oval = ('<w:r><w:pict><v:oval id="_x0000_s1027" style="width:90pt;height:54pt" fillcolor="#f4b183" '
            'strokecolor="#843c0c" strokeweight="1pt"><v:fill type="gradient" color2="#fbe5d6" angle="-90"/></v:oval></w:pict></w:r>')
    triangle = ('<w:r><w:pict><v:shape id="_x0000_s1028" coordsize="21600,21600" path="m10800,l21600,21600,,21600xe" '
                'style="width:60pt;height:54pt" fillcolor="#a9d18e" strokecolor="#375623" strokeweight="1pt"/></w:pict></w:r>')
    arrow = ('<w:r><w:pict><v:line id="_x0000_s1029" from="0,0" to="100pt,30pt" style="position:absolute;'
             'margin-left:0;margin-top:0;z-index:251670528;mso-position-horizontal-relative:text;'
             'mso-position-vertical-relative:text" strokecolor="#7030a0" strokeweight="2pt">'
             '<v:stroke dashstyle="dash" endarrow="block"/></v:line></w:pict></w:r>')
    floating = ('<w:r><w:pict><v:roundrect id="_x0000_s1030" arcsize="20%" style="position:absolute;margin-left:300pt;'
                'margin-top:4pt;width:126pt;height:60pt;z-index:251671552;mso-position-horizontal-relative:margin;'
                'mso-position-vertical-relative:paragraph" fillcolor="#fff2cc" strokecolor="#bf9000" strokeweight="1pt">'
                '<v:shadow on="t" color="#7f7f7f" offset="3pt,3pt"/><v:textbox><w:txbxContent>'
                + _small("浮动圆角矩形（四周型）", size=18) + '</w:txbxContent></v:textbox><w10:wrap type="square"/></v:roundrect></w:pict></w:r>')
    return (para("以下对象使用旧式 VML（w:pict）写法，模拟早期版本 Word 生成的文档：")
            + para(box + run("  ") + oval + run("  ") + triangle)
            + para(run("矩形应为浅蓝填充深蓝边框并含文字；椭圆为橙色纵向渐变；三角形为绿色。"))
            + para(floating + run("右侧是一个浮动的圆角矩形，带灰色阴影，正文按四周型环绕。" + _fill(120)))
            + para(arrow + run("本段起点处有一条紫色虚线箭头，从段落左上角斜向右下，长约 100 磅。"), '<w:spacing w:after="900"/>')
            + para("编辑要点：拖动浮动圆角矩形后，正文应重新环绕。"))


PROBES = {
    "C08-01": para(run("行内小图") + picture_run("rIdImg1", int(1.6 * CM), int(1.2 * CM), "行内小图")
                   + run("与文字处在同一行，图片底边落在基线上，本行行高随图片增大。"))
    + para("下方是一张独占一段、居中的嵌入型图片（12 × 9 厘米），四角依次为红、绿、黄、蓝色块，中央数字 1：")
    + para(picture_run("rIdImg1", 12 * CM, 9 * CM, "居中大图"), '<w:jc w:val="center"/>')
    + para(run("带 1 磅深灰边框的嵌入图片：") + picture_run("rIdImg2", 4 * CM, 3 * CM, "带边框图片", outline=line("404040", 1))),
    "C08-02": "".join([
        _wrap_block("四周型", "square", position("column", "left"), position("paragraph", 0)),
        _wrap_block("紧密型", "tight", position("column", "right"), position("paragraph", 0), disc=True),
        _wrap_block("穿越型", "through", position("column", "left"), position("paragraph", 0), disc=True),
        _wrap_block("上下型", "topAndBottom", position("column", "center"), position("paragraph", 0)),
        _wrap_block("衬于文字下方", "none", position("column", int(6 * CM)), position("paragraph", int(0.2 * CM)), behind=True),
        _wrap_block("浮于文字上方", "none", position("column", int(9 * CM)), position("paragraph", int(0.2 * CM))),
    ]),
    "C08-03": para(run("本页有五个浮动文本框，框内文字写明各自的水平与垂直定位基准。页面与页边距基准的两个框锚定在本段，位于页面底部。")
                   + _box_anchor("水平相对页面 1 厘米，垂直相对页面 24.5 厘米", position("page", int(1 * CM)), position("page", int(24.5 * CM)), "DEEBF7")
                   + _box_anchor("水平相对页边距右对齐，垂直相对页边距底对齐", position("margin", "right"), position("margin", "bottom"), "E2F0D9"))
    + para(_fill(80), _sect(1, False))
    + para(run("下面是两栏的连续节。右栏段落锚定一个水平相对栏居中的文本框。") + run(_fill(260)))
    + para(_box_anchor("水平相对栏居中，垂直相对段落 0.2 厘米", position("column", "center"), position("paragraph", int(0.2 * CM)), "FFF2CC")
           + run(_fill(260)), _sect(2))
    + para(_box_anchor("水平相对页边距左对齐，垂直相对段落 0.3 厘米", position("margin", "left"), position("paragraph", int(0.3 * CM)), "FCE4D6")
           + run(_fill(200)))
    + para(run("本段中间的位置锚定了一个文本框：") + _box_anchor("水平相对字符 0，垂直相对行 0", position("character", 0), position("line", 0), "EDEDED")
           + run(_fill(200))),
    "C08-04": table([
        "<w:tr>" + "".join(cell(c, 3008) for c in [
            para(picture_run("rIdImg3", 4 * CM, 3 * CM, "原图"), '<w:jc w:val="center"/>') + _small("原图"),
            para(picture_run("rIdImg3", int(2.6 * CM), int(2.55 * CM), "裁剪", crop=(10000, 10000, 25000, 5000)), '<w:jc w:val="center"/>')
            + _small("裁剪：左 10%、上 10%、右 25%、下 5%"),
            para(picture_run("rIdImg3", 4 * CM, 3 * CM, "旋转", rot=1800000), '<w:jc w:val="center"/>') + _small("顺时针旋转 30°"),
        ]) + "</w:tr>",
        "<w:tr>" + "".join(cell(c, 3008) for c in [
            para(picture_run("rIdImg3", 4 * CM, 3 * CM, "水平翻转", flip_h=True), '<w:jc w:val="center"/>') + _small("水平翻转：红块在右上"),
            para(picture_run("rIdImg3", 4 * CM, 3 * CM, "垂直翻转", flip_v=True), '<w:jc w:val="center"/>') + _small("垂直翻转：红块在左下"),
            para(picture_run("rIdImg3", 4 * CM, 3 * CM, "旋转并翻转", rot=5400000, flip_h=True), '<w:jc w:val="center"/>')
            + _small("旋转 90° 并水平翻转"),
        ]) + "</w:tr>",
    ], [3008, 3008, 3008]) + para("判读：原图四角为左上红、右上绿、右下黄、左下蓝，据此核对每张图的裁剪、旋转与翻转方向。"),
    "C08-05": para("预设形状与填充、线条（形状均为嵌入型）：")
    + para(_shape_run(prst("rect"), 3 * CM, 2 * CM, "纯色填充", solid("4472C4"), line("1F3864"))
           + run(" ") + _shape_run(prst("roundRect"), 3 * CM, 2 * CM, "渐变填充", GRAD, line("1F4E79"))
           + run(" ") + _shape_run(prst("ellipse"), 3 * CM, 2 * CM, "图案填充", PATT, line("C00000"), rgb="000000")
           + run(" ") + _shape_run(prst("triangle"), 3 * CM, 2 * CM, "无填充", "<a:noFill/>",
                                   line("7030A0", 1.5, '<a:prstDash val="dash"/>'), rgb="7030A0"), '<w:spacing w:after="200"/>')
    + para(_shape_run(prst("star5"), 3 * CM, 2 * CM, "", solid("FFC000"), '<a:ln w="57150" cmpd="dbl">' + solid("7F6000") + "</a:ln>")
           + run(" ") + _shape_run(prst("rightArrow"), 3 * CM, 2 * CM, "阴影", solid("70AD47"), line("375623") + SHADOW)
           + run(" ") + _shape_run(prst("heart"), 3 * CM, 2 * CM, "", solid("FF6699"), "<a:ln><a:noFill/></a:ln>")
           + run(" ") + _shape_run(prst("cloud"), 3 * CM, 2 * CM, "点线", solid("D9D9D9"),
                                   line("404040", 1, '<a:prstDash val="sysDot"/>'), rgb="000000"), '<w:spacing w:after="200"/>')
    + para("第一行：矩形纯色、圆角矩形纵向渐变、椭圆红色斜线图案、三角形紫色虚线无填充。"
           "第二行：五角星 4.5 磅双线边框、右箭头带右下阴影、心形无边框、云形灰色点线边框。"),
    "C08-06": para("自由曲线、连接线与箭头（嵌入型）：")
    + para(_shape_run(_custom("<a:moveTo>" + _pt(0, 60) + "</a:moveTo>" + "".join(f"<a:lnTo>{_pt(x, y)}</a:lnTo>" for x, y in
                              [(20, 0), (40, 45), (60, 10), (80, 55), (100, 20), (100, 100), (0, 100)]) + "<a:close/>"),
                      4 * CM, int(2.5 * CM), "", solid("9DC3E6"), line("1F4E79"))
           + run("  ") + _shape_run(_custom("<a:moveTo>" + _pt(0, 90) + "</a:moveTo><a:cubicBezTo>" + _pt(20, -20) + _pt(50, 120)
                                            + _pt(70, 30) + "</a:cubicBezTo><a:cubicBezTo>" + _pt(80, 0) + _pt(95, 10) + _pt(100, 40)
                                            + "</a:cubicBezTo>"), 4 * CM, int(2.5 * CM), "", "<a:noFill/>", line("C00000", 2.25, ARROW))
           + run("  ") + _shape_run(prst("straightConnector1"), 3 * CM, int(1.5 * CM), "", "", line("000000", 1.5,
                                    '<a:headEnd type="oval"/><a:tailEnd type="triangle"/>'), connector="", body="<wps:bodyPr/>"),
           '<w:spacing w:after="200"/>')
    + para(_shape_run(prst("bentConnector3"), 4 * CM, 2 * CM, "", "", line("2E75B6", 1.5, ARROW), connector="", body="<wps:bodyPr/>")
           + run("  ") + _shape_run(prst("curvedConnector3"), 4 * CM, 2 * CM, "", "", line("548235", 1.5,
                                    '<a:prstDash val="dash"/><a:headEnd type="stealth"/><a:tailEnd type="stealth"/>'),
                                    connector="", body="<wps:bodyPr/>")
           + run("  ") + _shape_run(prst("leftRightArrow"), 3 * CM, int(1.4 * CM), "", solid("ED7D31"), line("843C0C"))
           + run("  ") + _shape_run(prst("curvedRightArrow"), int(1.4 * CM), 2 * CM, "", solid("A5A5A5"), line("525252")),
           '<w:spacing w:after="200"/>')
    + para("第一行：蓝色闭合折线多边形、红色贝塞尔曲线末端三角箭头、黑色直线起点圆点终点三角箭头。"
           "第二行：蓝色肘形连接线带箭头、绿色虚线曲线连接线两端燕尾箭头、橙色左右箭头、灰色弧形箭头。"),
    "C08-07": para("嵌入型组合：矩形、椭圆、图片与一个嵌套组合（右箭头 + 五角星）组成一个整体：")
    + para(drawing(inline(graphic(URI_WPG, _group()), 12 * CM, int(4.5 * CM), "组合", lock_aspect=False), "wpg"),
           '<w:jc w:val="center"/>')
    + para(drawing(anchor(graphic(URI_WPG, _group()), 12 * CM, int(4.5 * CM), "浮动组合", position("column", "center"),
                          position("paragraph", int(0.5 * CM)), "topAndBottom", lock_aspect=False), "wpg")
           + run("本段锚定同一组合的浮动副本（上下型环绕，水平居中），组合整体移动时子对象相对位置不变。"))
    + para("编辑要点：单击组合应选中整体，再次单击可选中其中的子对象。"),
    "C08-08": para(drawing(anchor(graphic(URI_WPS, wsp(prst("rect"), int(5.5 * CM), int(3.2 * CM), fill=solid("FFF2CC"),
                                                       ln=line("BF9000", 1), text_box=True,
                                                       text=_small("浮动文本框", center=False, bold=True)
                                                       + _small("四周型环绕，水平相对栏右对齐。框内两段文字，第一段加粗。", center=False))),
                                  int(5.5 * CM), int(3.2 * CM), "文本框", position("column", "right"), position("paragraph", 0),
                                  lock_aspect=False), "wps")
                   + run(_fill(260)))
    + para("下面两个文本框互相链接：文字从左框溢出后接续到右框，右框本身不含独立文字。", '<w:spacing w:before="240"/>')
    + para(drawing(inline(graphic(URI_WPS, wsp(prst("rect"), 7 * CM, int(3 * CM), fill=solid("FFFFFF"), ln=line("2E75B6", 1),
                                               text_box=True, txbx_id=1,
                                               text=_small("链接文本框的文字从这里开始。" + _fill(150) + "这里已经流到了第二个文本框。" + _fill(60),
                                                           center=False))), 7 * CM, 3 * CM, "文本框 1", lock_aspect=False), "wps")
           + run("  ")
           + drawing(inline(graphic(URI_WPS, wsp(prst("rect"), 7 * CM, int(3 * CM), fill=solid("FFFFFF"), ln=line("2E75B6", 1),
                                               text_box=True, linked=(1, 1), body=body_pr("t"))), 7 * CM, 3 * CM, "文本框 2",
                            lock_aspect=False), "wps"))
    + para(run("无边框无填充的文本框：")
           + drawing(inline(graphic(URI_WPS, wsp(prst("rect"), 6 * CM, int(1.2 * CM), fill="<a:noFill/>", ln="<a:ln><a:noFill/></a:ln>",
                                               text_box=True, text=_small("没有边框也没有底色", center=False))), 6 * CM, int(1.2 * CM),
                            "文本框 3", lock_aspect=False), "wps"), '<w:spacing w:before="240"/>'),
    "C08-09": _smartart(),
    "C08-10": para("艺术字（Word 2013 起的文本效果写法）：")
    + para(_wordart_run("渐变艺术字", "textNoShape", 10 * CM, int(2.2 * CM), GRAD_TEXT, 72), '<w:jc w:val="center"/>')
    + para(_wordart_run("拱形艺术字", "textArchUp", 8 * CM, int(4 * CM), SOLID_TEXT, 56), '<w:jc w:val="center"/>')
    + para(_wordart_run("波形艺术字", "textWave1", 10 * CM, int(2.4 * CM), SOLID_TEXT, 60), '<w:jc w:val="center"/>')
    + para("第一行为橙到红的纵向渐变填充、深灰轮廓与阴影；第二行文字沿上拱弧线排列；第三行文字呈波浪形。"),
    "C08-11": para("绘图画布内有三个流程图形状、两条箭头连接线和一张图片，画布浅灰底色、灰色边框：")
    + para(drawing(inline(graphic(URI_WPC, _canvas()), 14 * CM, int(5.8 * CM), "绘图画布", lock_aspect=False), "wpc"),
           '<w:jc w:val="center"/>')
    + para("编辑要点：移动画布时其中所有对象一起移动。"),
    "C08-12": _vml(),
}

PARTS = {"word/media/image1.png": color_png("1", (90, 140, 200)), "word/media/image2.png": color_png("2", (110, 170, 90)),
         "word/media/image3.png": color_png("3", (200, 120, 90)), "word/media/image4.png": disc_png()}
RELS = "".join(image_rel(f"rIdImg{i}", f"media/image{i}.png") for i in range(1, 5))
CONTENT_TYPES: list[tuple[str, str]] = []
SECT = _sect(1)

if SMARTART:
    PARTS.update(_smartart_parts())
    _DGM = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
    RELS += "".join(f'<Relationship Id="{rid}" Type="{typ}" Target="diagrams/{name}.xml"/>' for rid, typ, name in [
        ("rIdDgmData", _DGM + "diagramData", "data1"), ("rIdDgmLayout", _DGM + "diagramLayout", "layout1"),
        ("rIdDgmStyle", _DGM + "diagramQuickStyle", "quickStyle1"), ("rIdDgmColors", _DGM + "diagramColors", "colors1"),
        ("rIdDgmDrawing", "http://schemas.microsoft.com/office/2007/relationships/diagramDrawing", "drawing1")])
    CONTENT_TYPES += [
        ("/word/diagrams/data1.xml", "application/vnd.openxmlformats-officedocument.drawingml.diagramData+xml"),
        ("/word/diagrams/layout1.xml", "application/vnd.openxmlformats-officedocument.drawingml.diagramLayout+xml"),
        ("/word/diagrams/quickStyle1.xml", "application/vnd.openxmlformats-officedocument.drawingml.diagramStyle+xml"),
        ("/word/diagrams/colors1.xml", "application/vnd.openxmlformats-officedocument.drawingml.diagramColors+xml"),
        ("/word/diagrams/drawing1.xml", "application/vnd.ms-office.drawingml.diagramDrawing+xml"),
    ]
