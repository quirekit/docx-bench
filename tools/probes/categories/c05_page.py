"""C05 页面与分节：每个探针以分节符收尾，页面属性写在该节的 sectPr 中。"""
from drawingml import IMAGE_REL, color_png
from helpers import SHAPETYPE_75
from ooxml import para, run
from sections import HF_STYLES, Package, end_section, ref, sect_pr, settings_with

TEXT = ("页面设置决定版心的位置与大小：纸张尺寸减去上下左右页边距与装订线即为正文区域。"
        "本段文字用于填充版心，便于观察左右边界与行宽。The text area equals the page size minus margins and gutter. ")
B5 = (10318, 14570)

pkg = Package()

SHAPETYPE_136 = (
    '<v:shapetype id="_x0000_t136" coordsize="21600,21600" o:spt="136" adj="10800" path="m@7,l@8,m@5,21600l@6,21600e">'
    '<v:formulas><v:f eqn="sum #0 0 10800"/><v:f eqn="prod #0 2 1"/><v:f eqn="sum 21600 0 @1"/><v:f eqn="sum 0 0 @2"/>'
    '<v:f eqn="sum 21600 0 @3"/><v:f eqn="if @0 @3 0"/><v:f eqn="if @0 21600 @1"/><v:f eqn="if @0 0 @2"/>'
    '<v:f eqn="if @0 @4 21600"/><v:f eqn="mid @5 @6"/><v:f eqn="mid @8 @5"/><v:f eqn="mid @7 @8"/><v:f eqn="mid @6 @7"/>'
    '<v:f eqn="sum @6 0 @5"/></v:formulas><v:path textpathok="t" o:connecttype="custom" '
    'o:connectlocs="@9,0;@10,10800;@11,21600;@12,10800" o:connectangles="270,180,90,0"/>'
    '<v:textpath on="t" fitshape="t"/><v:handles><v:h position="#0,bottomRight" xrange="6629,14971"/></v:handles>'
    '<o:lock v:ext="edit" text="t" shapetype="t"/></v:shapetype>'
)
CENTERED = ("mso-position-horizontal:center;mso-position-horizontal-relative:margin;"
            "mso-position-vertical:center;mso-position-vertical-relative:margin")

TEXT_WATERMARK = pkg.story("header", para(
    '<w:r><w:rPr><w:noProof/></w:rPr><w:pict>' + SHAPETYPE_136
    + '<v:shape id="PowerPlusWaterMarkObject1" o:spid="_x0000_s2049" type="#_x0000_t136" '
    'style="position:absolute;margin-left:0;margin-top:0;width:415.25pt;height:138.4pt;rotation:315;z-index:-251657216;'
    + CENTERED + '" o:allowincell="f" fillcolor="silver" stroked="f"><v:fill opacity=".5"/>'
    '<v:textpath style="font-family:&quot;宋体&quot;;font-size:1pt" string="内部资料"/></v:shape></w:pict></w:r>', style="Header"))

PICTURE_WATERMARK = pkg.story("header", para(
    '<w:r><w:rPr><w:noProof/></w:rPr><w:pict>' + SHAPETYPE_75
    + '<v:shape id="WordPictureWatermark1" o:spid="_x0000_s2050" type="#_x0000_t75" '
    'style="position:absolute;margin-left:0;margin-top:0;width:300pt;height:225pt;z-index:-251656192;'
    + CENTERED + '" o:allowincell="f"><v:imagedata r:id="rIdWatermarkImage" o:title="watermark" gain="19661f" '
    'blacklevel="22938f"/></v:shape></w:pict></w:r>', style="Header"),
    f'<Relationship Id="rIdWatermarkImage" Type="{IMAGE_REL}" Target="media/watermark1.png"/>')

BLANK_HEADER = pkg.story("header", para("", style="Header"))

PARTS = {**pkg.parts, "word/media/watermark1.png": color_png("ABCD", (90, 140, 200))}
RELS = "".join(pkg.rels)
CONTENT_TYPES = pkg.content_types
STYLES = HF_STYLES
SETTINGS = settings_with(head="<w:displayBackgroundShape/>")
BACKGROUND = '<w:background w:color="FFF2CC"/>'
SECT = sect_pr(refs=ref("header", "default", BLANK_HEADER))

GONGWEN_MARGINS = (2098, 1474, 1984, 1588)
COLUMN_TEXT = ("分栏把版心划分为若干等宽或不等宽的栏，文字先填满一栏再进入下一栏。连续分节符结束时，Word 会平衡各栏的高度。"
               "栏间距与分隔线属于节属性。")


def _grid_line(n: int) -> str:
    """Return the 28 characters of one line for the document grid probe.

    @param n Line number.
    @returns Text.
    """
    nums = "一二三四五六七八九十"
    label = f"第{nums[n - 1] if n <= 10 else '十' + nums[n - 11]}行"
    base = "文档网格每行二十八字每页二十二行"
    return label + (base * 2)[:28 - len(label)]


PROBES = {
    "C05-01": para("本探针跨 3 页：本页 A4 纵向，下一页 A4 横向，再下一页 B5（JIS）纵向。")
    + end_section("第 1 页：A4 纵向 210 × 297 mm。" + TEXT, sect_pr())
    + end_section("第 2 页：A4 横向 297 × 210 mm。" + TEXT * 2, sect_pr(size=(16838, 11906), landscape=True))
    + end_section("第 3 页：B5（JIS）纵向 182 × 257 mm。" + TEXT, sect_pr(size=B5)),
    "C05-02": para("上边距 3.7 cm、下边距 3.5 cm、左边距 2.8 cm、右边距 2.6 cm，左侧装订线 1 cm；"
                   "页眉距边界 1.5 cm、页脚距边界 1.75 cm。正文区域宽 14.6 cm（21 − 2.8 − 2.6 − 1）。")
    + para(TEXT * 3) + end_section(TEXT * 2, sect_pr(margins=GONGWEN_MARGINS, gutter=567)),
    "C05-03": para("本探针跨 4 页：第 1 页含第 1、2 节（第 2 节由连续分节符开始）；第 3 节由奇数页分节符开始，"
                   "其前会留出一张空白偶数页；第 4 节由偶数页分节符开始，紧随其后。")
    + end_section("第 1 节：由“下一页”分节符开始。", sect_pr())
    + end_section("第 2 节：由“连续”分节符开始，与第 1 节同在一页。", sect_pr(kind="continuous"))
    + end_section("第 3 节：由“奇数页”分节符开始，位于奇数页。", sect_pr(kind="oddPage"))
    + end_section("第 4 节：由“偶数页”分节符开始，位于偶数页。", sect_pr(kind="evenPage")),
    "C05-04": end_section("本页依次为单栏标题、等宽两栏（带分隔线）与不等宽三栏（带分隔线，第一栏末尾有分栏符）。", sect_pr())
    + para("【两栏】" + COLUMN_TEXT * 3) + end_section(COLUMN_TEXT * 2, sect_pr(
        kind="continuous", cols='<w:cols w:num="2" w:sep="1" w:space="425"/>'))
    + para(run("【三栏】第一栏宽 3.53 cm，本段末尾插入分栏符。") + '<w:r><w:br w:type="column"/></w:r>')
    + para("第二栏宽 4.59 cm：" + COLUMN_TEXT * 2)
    + end_section("第三栏宽 6.33 cm：" + COLUMN_TEXT * 2, sect_pr(
        kind="continuous", cols='<w:cols w:num="3" w:sep="1" w:space="420" w:equalWidth="0"><w:col w:w="2000" w:space="420"/>'
                                '<w:col w:w="2600" w:space="420"/><w:col w:w="3586"/></w:cols>')),
    "C05-05": para("公文版心：每行 28 字，每页 22 行。")
    + "".join(para(_grid_line(n)) for n in range(1, 16))
    + end_section(_grid_line(16), sect_pr(
        margins=GONGWEN_MARGINS, grid='<w:docGrid w:type="linesAndChars" w:linePitch="579" w:charSpace="21679"/>')),
    "C05-06": para("页面四周有边框：上、左为外粗内细的双线，下、右为外细内粗的双线，深蓝色 3 磅，距页面边缘 24 磅。")
    + end_section(TEXT * 3, sect_pr(borders=(
        '<w:pgBorders w:offsetFrom="page">'
        '<w:top w:val="thinThickSmallGap" w:sz="24" w:space="24" w:color="1F3864"/>'
        '<w:left w:val="thinThickSmallGap" w:sz="24" w:space="24" w:color="1F3864"/>'
        '<w:bottom w:val="thickThinSmallGap" w:sz="24" w:space="24" w:color="1F3864"/>'
        '<w:right w:val="thickThinSmallGap" w:sz="24" w:space="24" w:color="1F3864"/></w:pgBorders>'))),
    "C05-07": para("本节开启行号：每行编号、每页重新开始、距正文 0.5 cm。下面第三段设置了“取消行号”，其各行不编号也不计数。")
    + para(TEXT * 2) + para(TEXT)
    + para("本段取消行号。" + TEXT, "<w:suppressLineNumbers/>")
    + para(TEXT * 2)
    + end_section(TEXT, sect_pr(ln_num='<w:lnNumType w:countBy="1" w:distance="284" w:restart="newPage"/>')),
    "C05-08": para("本探针跨 2 页：本页内容在版心内垂直居中；下一页内容底端对齐。")
    + end_section(TEXT, sect_pr(v_align="center"))
    + end_section("本页内容底端对齐。" + TEXT, sect_pr(v_align="bottom")),
    "C05-09": para("本探针跨 2 页：本页页眉中有倾斜的半透明文字水印“内部资料”；下一页为冲蚀效果的图片水印。")
    + end_section(TEXT * 2, sect_pr(refs=ref("header", "default", TEXT_WATERMARK)))
    + end_section("图片水印页。" + TEXT * 2, sect_pr(refs=ref("header", "default", PICTURE_WATERMARK))),
    "C05-10": para("页面颜色为浅黄色（FFF2CC）。页面颜色是文档级设置，本文档每一页都应显示该背景色；"
                   "打印时默认不输出背景色。本节页眉为空，以截断上一探针的水印页眉。") + para(TEXT * 2),
}
