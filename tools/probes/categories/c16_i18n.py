"""C16 国际化：从右到左段落与表格、多文种混排、印地语与泰语等复杂文字。"""
from helpers import cell, table
from ooxml import para, run

P_GAP = '<w:spacing w:after="200"/>'
ARABIC = '<w:rFonts w:cs="Arial"/><w:rtl/><w:lang w:bidi="ar-SA"/>'
HEBREW = '<w:rFonts w:cs="Arial"/><w:rtl/><w:lang w:bidi="he-IL"/>'
HINDI = '<w:rFonts w:ascii="Nirmala UI" w:hAnsi="Nirmala UI" w:cs="Nirmala UI"/><w:sz w:val="28"/><w:szCs w:val="28"/><w:cs/><w:lang w:bidi="hi-IN"/>'
THAI = '<w:rFonts w:ascii="Tahoma" w:hAnsi="Tahoma" w:cs="Tahoma"/><w:sz w:val="28"/><w:szCs w:val="28"/><w:cs/><w:lang w:bidi="th-TH"/>'
JAPANESE = '<w:rFonts w:eastAsia="MS Mincho" w:hint="eastAsia"/><w:lang w:eastAsia="ja-JP"/>'
KOREAN = '<w:rFonts w:eastAsia="Malgun Gothic" w:hint="eastAsia"/><w:lang w:eastAsia="ko-KR"/>'
RTL_P = "<w:bidi/>" + P_GAP


def rtl_cell(text: str, rpr: str, width: int) -> str:
    """Return a cell holding one right-to-left paragraph.

    @param text Cell text.
    @param rpr Run properties.
    @param width Cell width in twips.
    @returns w:tc XML.
    """
    return cell(para(run(text, rpr), "<w:bidi/>"), width)


PROBES = {
    "C16-01": "".join([
        para(run("下面两段为从右到左段落（段落方向 bidi），应右对齐、从右向左书写：")),
        para(run("مرحبا بالعالم، هذه فقرة من اليمين إلى اليسار.", ARABIC), RTL_P),
        para(run("שלום עולם, זו פסקה מימין לשמאל.", HEBREW), RTL_P),
        para(run("阿拉伯文段落中嵌入数字与英文，数字与英文保持从左到右：")),
        para(run("السعر ", ARABIC) + run("120", ARABIC) + run(" دولار في عام ", ARABIC) + run("2026", ARABIC)
             + run(" ", ARABIC) + run("Word 2016") + run(" .", ARABIC), RTL_P),
        para(run("从右到左表格（bidiVisual）：第一列应位于最右侧。"), P_GAP),
        table([
            "<w:tr>" + rtl_cell("المنتج", ARABIC, 3000) + rtl_cell("الكمية", ARABIC, 3000) + rtl_cell("1 第一列", "", 3000) + "</w:tr>",
            "<w:tr>" + rtl_cell("كتاب", ARABIC, 3000) + rtl_cell("12", ARABIC, 3000) + rtl_cell("2 第一列", "", 3000) + "</w:tr>",
        ], [3000, 3000, 3000], "<w:bidiVisual/>"),
        para(""),
    ]),
    "C16-02": "".join([
        para(run("同一段落混排：中文、") + run("English text, ") + run("日本語のテキスト、", JAPANESE)
             + run("한국어 텍스트、", KOREAN) + run("العربية", ARABIC) + run(" 与数字 12345。"), P_GAP),
        para(run("中文与英文之间自动加空：Word测试2026年版本v1.2结束。"), P_GAP),
        para(run("关闭自动加空：Word测试2026年版本v1.2结束。"),
             '<w:autoSpaceDE w:val="0"/><w:autoSpaceDN w:val="0"/>' + P_GAP),
        para(run("日文假名与汉字：") + run("東京は日本の首都です。カタカナとひらがな。", JAPANESE), P_GAP),
        para(run("韩文：") + run("안녕하세요. 대한민국의 수도는 서울입니다.", KOREAN), P_GAP),
    ]),
    "C16-03": "".join([
        para(run("印地语（天城文，连字与元音符号应正确组合）：")),
        para(run("नमस्ते दुनिया। हिन्दी भारत की एक प्रमुख भाषा है।", HINDI), P_GAP),
        para(run("泰语（声调符号叠放正确，无空格长句按词断行）：")),
        para(run("สวัสดีชาวโลก " + "ภาษาไทยเป็นภาษาที่ไม่มีการเว้นวรรคระหว่างคำจึงต้องตัดคำตามพจนานุกรม" * 3,
                 THAI), P_GAP),
    ]),
}
