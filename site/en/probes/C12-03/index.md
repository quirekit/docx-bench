# C12-03 Moved tracked change

> HTML: https://quirekit.github.io/docx-bench/en/probes/C12-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C12-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md

C12 Review · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Accept one move change
- **Test file**: [documents/probes/docx/C12-审阅.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C12-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Unavailable | Partial | Partial |
| [WPS Office (web)](#kdocs) | Deviation | — | Preserved | Preserved |
| [MROffice](#mroffice) | Deviation | — | Pending review | Pending review |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | — | Preserved | Preserved |
| [Univer](#univer) | Missing | — | Lost | Lost |
| [JitWord](#jitword) | Wrong | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged in the interface: a move is shown as a plain insertion, the deletion at the original position is only listed in the comment box, and there is no move mark; after the round trip the author color order of the move changes

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C12/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Unavailable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: According to the new pages: the moved paragraph C has marks at both start and end, but is shown in the ordinary insertion/deletion style rather than Word's move style; the export loses moveFrom/moveToRangeStart, and after reopening in Word they become ordinary insertions/deletions

**Editing** (UI verdict: Unavailable): The moved tracked change is split into an ordinary insertion and deletion; “Accept current change” and Accept on the change card both have no effect, and paragraph 丙 stays in both places.

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C12/p03.webp)

*Round trip: QuireKit Classic's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word opening QuireKit Classic's as-opened export](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export/p03.webp)
- ![Word opening QuireKit Classic's edited export](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export-edited/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The move is shown as an ordinary insertion; the deletion at the original position is not inline and is only listed in the comment pane, and that comment box is pushed to the next page; the export lowers compatibility mode to 14 (Word 2010); when reopened in Word, the last line of justified paragraphs, spacing and line wrapping between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced after text reflows with the columns; these changes are not counted against individual probes

*WPS Office (web) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C12/p03.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: 12-07 补测 pages：丙段新旧位置都有标记，但按普通插入/删除样式显示（青绿下划线、红色删除线），不是 Word 的绿色双线移动样式；导出需登录，往返待补跑

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C12/p03.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 界面：移动修订以绿色双删除线/双下划线标示

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p03.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 编辑器渲染：移动修订以绿色双下划线/双删除线标示，带修订竖线

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p03.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Moved paragraph 丙 has a green double underline at the new position and a green double strikethrough at the original position, matching Word’s move style; the change bar is red (black in Word); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C12/p03.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 界面：移动以双下划线/双删除线标示（蓝色，Word 为绿色）

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C12/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Web interface: moves are marked with green double underline/double strikethrough; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p03.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: 界面：移动的丙段新位置绿色双下划线、原位置绿色双删除线，与 Word 移动样式一致；无修订竖线

**Editing** (UI verdict: Editable): In the Changes panel, click ✓ to accept "Moved here" (pending 18 → 16) (→ 16); afterwards "丙段" appears once on this page.

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The moved paragraph 丙 is marked at both start and end, but is shown in the ordinary insertion/deletion style (single underline, single strikethrough, red and green) rather than Word’s move style

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C12/p03.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: 界面：丙段只在新位置以普通文字出现，原位置与移动标记都不显示，修订被直接接受

*Univer display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C12/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p03.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: 界面：丙段在新旧两处都按普通文字显示、没有任何移动标记，读者看到的是重复段落；两处丙段字号也大于正文

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

[← C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) · [C12-04 Table row insert and delete tracked changes →](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
