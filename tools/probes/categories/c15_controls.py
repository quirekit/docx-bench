"""C15 控件与对象：内容控件、重复节、旧式窗体域、嵌入 Excel 对象预览图与嵌入字体说明。"""
from itertools import count

from helpers import IMAGE_REL, cell, legacy_object, sheet_preview, table
from ooxml import para, run

P_GAP = '<w:spacing w:after="200"/>'
GOTHIC = '<w:rFonts w:ascii="MS Gothic" w:eastAsia="MS Gothic" w:hAnsi="MS Gothic" w:hint="eastAsia"/>'
_ids = count(41000001)


def sdt(kind: str, content: str, alias: str, block: bool = False, rpr: str = "") -> str:
    """Return a content control.

    @param kind Type-specific w:sdtPr children; empty for a rich text control.
    @param content Inner content: runs for inline controls, blocks or rows for block controls.
    @param alias Control title shown by Word.
    @param block Whether the control wraps block-level content.
    @param rpr Run properties of the control, written first in w:sdtPr.
    @returns w:sdt XML.
    """
    end = "" if block else "<w:sdtEndPr/>"
    props = f"<w:rPr>{rpr}</w:rPr>" if rpr else ""
    return (f'<w:sdt><w:sdtPr>{props}<w:alias w:val="{alias}"/><w:tag w:val="{alias}"/><w:id w:val="{next(_ids)}"/>{kind}</w:sdtPr>'
            f"{end}<w:sdtContent>{content}</w:sdtContent></w:sdt>")


def _item(text: str) -> str:
    """Return one dropdown list item.

    @param text Display text and value.
    @returns w:listItem XML.
    """
    return f'<w:listItem w:displayText="{text}" w:value="{text}"/>'


DATE = ('<w:date w:fullDate="2026-03-15T00:00:00Z"><w:dateFormat w:val="yyyy年M月d日"/><w:lid w:val="zh-CN"/>'
        '<w:storeMappedDataAs w:val="dateTime"/><w:calendar w:val="gregorian"/></w:date>')


def checkbox(checked: bool) -> str:
    """Return a Word 2010 checkbox content control.

    @param checked Initial state.
    @returns w:sdt XML.
    """
    kind = (f'<w14:checkbox><w14:checked w14:val="{1 if checked else 0}"/>'
            '<w14:checkedState w14:val="2612" w14:font="MS Gothic"/><w14:uncheckedState w14:val="2610" w14:font="MS Gothic"/></w14:checkbox>')
    return sdt(kind, run("☒" if checked else "☐", GOTHIC), "复选框", rpr=GOTHIC)


def form_field(kind: str, name: str, ffdata: str, result: str | None) -> str:
    """Return a legacy form field wrapped in its bookmark.

    @param kind FORMTEXT, FORMCHECKBOX or FORMDROPDOWN.
    @param name Bookmark and field name.
    @param ffdata Type-specific w:ffData children.
    @param result Displayed result for text fields; None for check boxes and dropdowns.
    @returns Run-level XML.
    """
    bid = next(_ids) % 1000
    out = (f'<w:bookmarkStart w:id="{bid}" w:name="{name}"/><w:r><w:fldChar w:fldCharType="begin"><w:ffData>'
           f'<w:name w:val="{name}"/><w:enabled/><w:calcOnExit w:val="0"/>{ffdata}</w:ffData></w:fldChar></w:r>'
           f'<w:r><w:instrText xml:space="preserve"> {kind} </w:instrText></w:r>')
    if result is not None:
        out += '<w:r><w:fldChar w:fldCharType="separate"/></w:r>' + run(result, "<w:noProof/>")
    return out + f'<w:r><w:fldChar w:fldCharType="end"/></w:r><w:bookmarkEnd w:id="{bid}"/>'


def _member_row(name: str, role: str) -> str:
    """Return one repeating section item holding a table row.

    @param name Member name placeholder.
    @param role Member role.
    @returns Row-level w:sdt XML.
    """
    row = f"<w:tr>{cell(name, 3000)}{cell(role, 3000)}</w:tr>"
    return sdt("<w15:repeatingSectionItem/>", row, "成员", block=True)


PROBES = {
    "C15-01": "".join([
        para(run("纯文本：") + sdt("<w:text/>", run("纯文本控件内容"), "纯文本"), P_GAP),
        para(run("格式文本：") + sdt("", run("格式文本") + run("可含加粗", "<w:b/>") + run("与") + run("红字", '<w:color w:val="FF0000"/>'),
                                    "格式文本"), P_GAP),
        para(run("下拉列表：") + sdt('<w:dropDownList w:lastValue="选项二">' + _item("选项一") + _item("选项二") + _item("选项三")
                                    + "</w:dropDownList>", run("选项二"), "下拉列表"), P_GAP),
        para(run("组合框：") + sdt("<w:comboBox>" + _item("北区") + _item("南区") + "</w:comboBox>", run("东区（手工输入）"), "组合框"), P_GAP),
        para(run("日期：") + sdt(DATE, run("2026年3月15日"), "日期"), P_GAP),
        para(run("复选框：已选 ") + checkbox(True) + run("，未选 ") + checkbox(False), P_GAP),
    ]),
    "C15-02": para(run("重复节内容控件包住表格行，每一行是一个重复项，末行右侧可见“+”添加按钮："), P_GAP) + table([
        f"<w:tr>{cell(para(run('姓名', '<w:b/>')), 3000)}{cell(para(run('职责', '<w:b/>')), 3000)}</w:tr>",
        sdt("<w15:repeatingSection/>", _member_row("成员一", "负责起草") + _member_row("成员二", "负责校对")
            + _member_row("成员三", "负责排版"), "成员列表", block=True),
    ], [3000, 3000]) + para(""),
    "C15-03": "".join([
        para(run("文字型窗体域：") + form_field("FORMTEXT", "文字1", '<w:textInput><w:default w:val="默认文字"/><w:maxLength w:val="20"/></w:textInput>',
                                         "默认文字"), P_GAP),
        para(run("复选框型窗体域（选中）：") + form_field("FORMCHECKBOX", "复选1", '<w:checkBox><w:sizeAuto/><w:default w:val="1"/></w:checkBox>', None)
             + run("  （未选）：") + form_field("FORMCHECKBOX", "复选2", '<w:checkBox><w:sizeAuto/><w:default w:val="0"/></w:checkBox>', None), P_GAP),
        para(run("下拉型窗体域（当前为第二项）：") + form_field(
            "FORMDROPDOWN", "下拉1",
            '<w:ddList><w:result w:val="1"/><w:listEntry w:val="甲方案"/><w:listEntry w:val="乙方案"/><w:listEntry w:val="丙方案"/></w:ddList>',
            None), P_GAP),
        para(run("窗体域在未保护的文档中显示灰色底纹，结果文字与 Word 一致。"), P_GAP),
    ]),
    "C15-04": "".join([
        para(run("本探针仅检验嵌入 Excel 对象预览图的显示：手写源文件无法生成嵌入工作簿的 OLE 二进制，"
                 "下方对象只携带预览图，不可双击编辑。"), P_GAP),
        para(legacy_object("rIdSheetPreview", 1026, 270, 90, True)),
        para(run("预览图应为四列四行的表格区域，按原尺寸 270×90 磅显示。"), P_GAP),
    ]),
    "C15-05": "".join([
        para(run("本探针需手工制作：嵌入字体要求字体许可允许嵌入且可再分发，手写源文件不附带字体文件。"
                 "请在 Word 中用一款允许嵌入的开源字体（例如思源宋体）排出下面的示例，勾选“将字体嵌入文件”后另存。"), P_GAP),
        para(run("嵌入字体示例：永和九年，岁在癸丑。The quick brown fox.",
                 '<w:rFonts w:ascii="Source Han Serif SC" w:eastAsia="Source Han Serif SC" w:hAnsi="Source Han Serif SC"/>'
                 '<w:sz w:val="32"/>'), P_GAP),
        para(run("判定：在未安装该字体的环境中，示例文字仍以嵌入字体显示。"), P_GAP),
    ]),
}

PARTS = {"word/media/sheet1.png": sheet_preview()}
RELS = f'<Relationship Id="rIdSheetPreview" Type="{IMAGE_REL}" Target="media/sheet1.png"/>'
