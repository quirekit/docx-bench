"""C01 字符格式：每个探针一页，内容覆盖 catalog 中的判定要点。"""
from ooxml import para, run

SAMPLE = "永和九年，岁在癸丑。The quick brown fox 0123456789."


def _line(label: str, rpr: str, text: str = SAMPLE) -> str:
    """Return a labelled sample paragraph.

    @param label Plain-format label naming the variant.
    @param rpr Run properties applied to the sample text.
    @param text Sample text.
    @returns Paragraph XML.
    """
    return para(run(f"{label}：") + run(text, rpr), "<w:spacing w:after=\"120\"/>")


CN_SIZES = [("初号", 84), ("小初", 72), ("一号", 52), ("小一", 48), ("二号", 44), ("小二", 36), ("三号", 32),
            ("小三", 30), ("四号", 28), ("小四", 24), ("五号", 21), ("小五", 18), ("六号", 15), ("小六", 13),
            ("七号", 11), ("八号", 10)]

PROBES = {
    "C01-01": "".join([
        _line("宋体 + Times New Roman", '<w:rFonts w:ascii="Times New Roman" w:eastAsia="宋体" w:hAnsi="Times New Roman"/>'),
        _line("黑体 + Arial", '<w:rFonts w:ascii="Arial" w:eastAsia="黑体" w:hAnsi="Arial"/>'),
        _line("仿宋 + Courier New", '<w:rFonts w:ascii="Courier New" w:eastAsia="仿宋" w:hAnsi="Courier New"/>'),
        _line("楷体 + Georgia", '<w:rFonts w:ascii="Georgia" w:eastAsia="楷体" w:hAnsi="Georgia"/>'),
    ]),
    "C01-02": "".join(para(run(f"{n} 字号文字 Ag", f'<w:sz w:val="{v}"/><w:szCs w:val="{v}"/>')) for n, v in CN_SIZES)
    + "".join(para(run(f"{v // 2} 磅文字 Ag", f'<w:sz w:val="{v}"/><w:szCs w:val="{v}"/>')) for v in (10, 16, 24, 48, 72)),
    "C01-03": "".join(_line(lbl, f'<w:u w:val="{val}"{color}/>') for lbl, val, color in [
        ("单线", "single", ""), ("双线", "double", ""), ("粗线", "thick", ""), ("点线", "dotted", ""),
        ("波浪线", "wave", ""), ("虚线", "dash", ""), ("点划线", "dotDash", ""), ("仅字下划线", "words", ""),
        ("红色单线", "single", ' w:color="FF0000"'),
    ]),
    "C01-04": _line("删除线", "<w:strike/>") + _line("双删除线", "<w:dstrike/>"),
    "C01-05": para(run("水分子 H") + run("2", '<w:vertAlign w:val="subscript"/>') + run("O，面积 m")
                   + run("2", '<w:vertAlign w:val="superscript"/>') + run("，提升 3 磅：") + run("升高", '<w:position w:val="6"/>')
                   + run("，降低 3 磅：") + run("降低", '<w:position w:val="-6"/>') + run("。")),
    "C01-06": _line("加宽 3 磅", '<w:spacing w:val="60"/>') + _line("紧缩 1 磅", '<w:spacing w:val="-20"/>')
    + _line("缩放 200%", '<w:w w:val="200"/>', "缩放文字 Scale") + _line("缩放 50%", '<w:w w:val="50"/>', "缩放文字 Scale"),
    "C01-07": _line("黄色突出显示", '<w:highlight w:val="yellow"/>') + _line("绿色突出显示", '<w:highlight w:val="green"/>')
    + _line("灰色底纹", '<w:shd w:val="clear" w:color="auto" w:fill="D9D9D9"/>')
    + _line("图案底纹", '<w:shd w:val="pct25" w:color="0070C0" w:fill="FFFFFF"/>'),
    "C01-08": _line("字符边框", '<w:bdr w:val="single" w:sz="4" w:space="0" w:color="auto"/>')
    + _line("红色双线边框", '<w:bdr w:val="double" w:sz="4" w:space="0" w:color="FF0000"/>'),
    "C01-09": _line("着重号（点）", '<w:em w:val="dot"/>', "着重号加在每个汉字下方") + _line("着重号（逗号）", '<w:em w:val="comma"/>', "逗号形着重号"),
    "C01-10": para(run("下一句是隐藏文字，正常显示时不可见也不占位：【") + run("这是一段隐藏文字", "<w:vanish/>") + run("】括号应紧挨在一起。")),
    "C01-11": _line("全部大写", "<w:caps/>", "all caps text") + _line("小型大写字母", "<w:smallCaps/>", "Small Caps Text"),
    "C01-12": _line("阴影", "<w:shadow/>") + _line("空心", "<w:outline/>") + _line("阴文", "<w:imprint/>") + _line("阳文", "<w:emboss/>"),
    "C01-13": _line("主题标题字体", '<w:rFonts w:asciiTheme="majorHAnsi" w:eastAsiaTheme="majorEastAsia" w:hAnsiTheme="majorHAnsi"/>')
    + _line("主题颜色 强调文字 1", '<w:color w:val="4472C4" w:themeColor="accent1"/>')
    + _line("主题颜色 强调文字 2 深色 25%", '<w:color w:val="C45911" w:themeColor="accent2" w:themeShade="BF"/>'),
}
