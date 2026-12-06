"""C13 公式：OMML 行内与显示公式、编号、常见结构，以及只带预览图的旧式公式对象。"""
from xml.sax.saxutils import escape

from helpers import IMAGE_REL, equation_preview, legacy_object
from ooxml import para, run

MATH_RPR = '<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr>'


def r(text: str, plain: bool = False) -> str:
    """Return a math run.

    @param text Math text.
    @param plain Whether to use upright (non-italic) style, as for function names and units.
    @returns m:r XML.
    """
    sty = '<m:rPr><m:sty m:val="p"/></m:rPr>' if plain else ""
    return f"<m:r>{sty}{MATH_RPR}<m:t>{escape(text)}</m:t></m:r>"


def e(content: str, tag: str = "e") -> str:
    """Wrap math content in an argument element.

    @param content Math XML or plain math text.
    @param tag Argument element name without prefix.
    @returns Argument XML.
    """
    if not content.startswith("<"):
        content = r(content)
    return f"<m:{tag}>{content}</m:{tag}>"


def frac(num: str, den: str, kind: str | None = None) -> str:
    """Return a fraction.

    @param num Numerator.
    @param den Denominator.
    @param kind Optional fraction type such as lin or skw.
    @returns m:f XML.
    """
    pr = f'<m:fPr><m:type m:val="{kind}"/></m:fPr>' if kind else ""
    return f"<m:f>{pr}{e(num, 'num')}{e(den, 'den')}</m:f>"


def sup(base: str, s: str) -> str:
    """Return a superscript.

    @param base Base.
    @param s Superscript.
    @returns m:sSup XML.
    """
    return f"<m:sSup>{e(base)}{e(s, 'sup')}</m:sSup>"


def sub(base: str, s: str) -> str:
    """Return a subscript.

    @param base Base.
    @param s Subscript.
    @returns m:sSub XML.
    """
    return f"<m:sSub>{e(base)}{e(s, 'sub')}</m:sSub>"


def subsup(base: str, lo: str, hi: str) -> str:
    """Return a combined sub- and superscript.

    @param base Base.
    @param lo Subscript.
    @param hi Superscript.
    @returns m:sSubSup XML.
    """
    return f"<m:sSubSup>{e(base)}{e(lo, 'sub')}{e(hi, 'sup')}</m:sSubSup>"


def rad(body: str, degree: str | None = None) -> str:
    """Return a radical.

    @param body Radicand.
    @param degree Root degree, or None for a square root.
    @returns m:rad XML.
    """
    if degree is None:
        return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/>{e(body)}</m:rad>'
    return f"<m:rad>{e(degree, 'deg')}{e(body)}</m:rad>"


def delim(body: str, beg: str = "(", end: str = ")") -> str:
    """Return a delimiter pair around one argument.

    @param body Enclosed math.
    @param beg Opening character; empty hides it.
    @param end Closing character; empty hides it.
    @returns m:d XML.
    """
    pr = "" if (beg, end) == ("(", ")") else f'<m:dPr><m:begChr m:val="{escape(beg)}"/><m:endChr m:val="{escape(end)}"/></m:dPr>'
    return f"<m:d>{pr}{e(body)}</m:d>"


def nary(chr_: str | None, lo: str, hi: str, body: str, loc: str) -> str:
    """Return an n-ary operator such as an integral or a sum.

    @param chr_ Operator character; None keeps Word's default integral sign.
    @param lo Lower limit.
    @param hi Upper limit.
    @param body Operand.
    @param loc Limit location: subSup or undOvr.
    @returns m:nary XML.
    """
    pr = (f'<m:chr m:val="{chr_}"/>' if chr_ else "") + f'<m:limLoc m:val="{loc}"/>'
    pr += ('<m:subHide m:val="1"/>' if not lo else "") + ('<m:supHide m:val="1"/>' if not hi else "")
    lo_xml = e(lo, "sub") if lo else "<m:sub/>"
    hi_xml = e(hi, "sup") if hi else "<m:sup/>"
    return f'<m:nary><m:naryPr>{pr}</m:naryPr>{lo_xml}{hi_xml}{e(body)}</m:nary>'


def matrix(rows: list[list[str]]) -> str:
    """Return a matrix with centred columns.

    @param rows Cell texts by row.
    @returns m:m XML.
    """
    mcs = f'<m:mcs><m:mc><m:mcPr><m:count m:val="{len(rows[0])}"/><m:mcJc m:val="center"/></m:mcPr></m:mc></m:mcs>'
    body = "".join("<m:mr>" + "".join(e(c) for c in row) + "</m:mr>" for row in rows)
    return f"<m:m><m:mPr>{mcs}</m:mPr>{body}</m:m>"


def omath(content: str) -> str:
    """Return an inline math zone.

    @param content Math XML.
    @returns m:oMath XML.
    """
    return f"<m:oMath>{content}</m:oMath>"


def display(content: str) -> str:
    """Return a centred display equation paragraph.

    @param content Math XML.
    @returns w:p XML.
    """
    return (f'<w:p><m:oMathPara><m:oMathParaPr><m:jc m:val="center"/></m:oMathParaPr>'
            f"{omath(content)}</m:oMathPara></w:p>")


def numbered(content: str, number: int) -> str:
    """Return an equation numbered with a centre tab and a right tab.

    @param content Math XML.
    @param number Equation number.
    @returns w:p XML.
    """
    tabs = '<w:tabs><w:tab w:val="center" w:pos="4513"/><w:tab w:val="right" w:pos="9026"/></w:tabs>'
    return para("<w:r><w:tab/></w:r>" + omath(content) + "<w:r><w:tab/></w:r>" + run(f"({number})"), tabs)


PROBES = {
    "C13-01": "".join([
        para(run("质能方程 ") + omath(r("E=m") + sup("c", "2")) + run(" 写在句子中间，与正文基线对齐。")),
        para(run("行内分式 ") + omath(frac("a", "b") + r("+") + frac("1", "2")) + run(" 应缩小显示，不撑开过多行距；"
                                                                          "行内根式 ") + omath(rad("2")) + run(" 与行内下标 ")
             + omath(sub("x", "i")) + run(" 同理。")),
        para(run("线性分式 ") + omath(frac("1", "4", "lin")) + run(" 与斜分式 ") + omath(frac("3", "8", "skw")) + run("。")),
    ]),
    "C13-02": "".join([
        para(run("显示公式（独立成段，居中）：")),
        display(sup("a", "2") + r("+") + sup("b", "2") + r("=") + sup("c", "2")),
        para(run("带编号的公式（居中制表位放公式，右对齐制表位放编号）：")),
        numbered(r("F=ma"), 1),
        numbered(r("x=") + frac(r("−b±") + rad(sup("b", "2") + r("−4ac")), "2a"), 2),
    ]),
    "C13-03": "".join([
        display(frac(r("x+1"), r("x−1")) + r("+") + frac(frac("1", "2"), r("3"))),
        display(rad(r("x+y")) + r("+") + rad(r("27"), "3") + r("=") + rad(sup("a", "2") + r("+") + sup("b", "2"))),
        display(sup("x", "2") + r("+") + sub("x", "1") + r("+") + subsup("x", "i", "n") + r("+") + sup("e", r("−") + frac("t", "τ"))),
    ]),
    "C13-04": "".join([
        para(run("三阶矩阵（方括号）：")),
        display(r("A=") + delim(matrix([["1", "0", "2"], ["−1", "3", "1"], ["4", "2", "0"]]), "[", "]")),
        para(run("分段函数（左花括号与方程组，按 & 对齐）：")),
        display(r("f") + delim("x") + r("=") + delim(
            "<m:eqArr>" + e(r("x,&x≥0")) + e(r("−x,&x<0")) + "</m:eqArr>",
            "{", "")),
    ]),
    "C13-05": "".join([
        display(nary(None, "0", "1", sup("x", "2") + r("dx"), "subSup") + r("=") + frac("1", "3")),
        display(nary("∑", r("i=1"), "n", "i", "undOvr") + r("=") + frac(r("n") + delim(r("n+1")), "2")),
        display("<m:func><m:fName><m:limLow>" + e(r("lim", True)) + e(r("n→∞"), "lim") + "</m:limLow></m:fName>"
                + e(sup(delim(r("1+") + frac("1", "n")), "n")) + "</m:func>" + r("=e")),
        display(nary("∬", "D", "", r("f") + delim("x,y") + r("dxdy"), "subSup")),
    ]),
    "C13-06": "".join([
        para(run("本探针仅检验旧式公式对象（Equation 3.0 / MathType）预览图的显示：手写源文件无法生成 OLE 二进制，"
                 "下方对象只携带预览图，不可双击编辑。")),
        para(run("旧式公式对象：") + legacy_object("rIdEqPreview", 1025, 120, 32, True) + run(" 应显示为 x²+y²=r² 的图片。")),
    ]),
}

PARTS = {"word/media/equation1.png": equation_preview()}
RELS = f'<Relationship Id="rIdEqPreview" Type="{IMAGE_REL}" Target="media/equation1.png"/>'
