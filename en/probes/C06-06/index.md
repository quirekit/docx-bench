# C06-06 Pictures, tables and floating objects in headers

> HTML: https://quirekit.github.io/docx-bench/en/probes/C06-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md

C06 Headers, footers and page numbers · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Move the picture in the header and change the cell text of the header table.
- **Test file**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C06-06.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Header picture, table and floating picture match; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C06/p13.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The embedded picture, the right-aligned table and the floating picture at the top right are in consistent positions (the header is shown dimmed).

**Editing** (UI verdict: Partial): The header table cell can be typed in and the floating picture can be dragged, but the mouse cannot click into the header table cell, which can only be entered from the header paragraph with the arrow keys.

**Export check** (Preserved): Floating picture position changed; table cell text changed

*QuireKit Classic display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C06/p13.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-06-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): The header table cell can be typed in directly (the export contains “已修改”), but the header floating picture can only be selected, and dragging only brings up the right-click menu, so its position cannot be moved

**Export check** (Partial): Floating picture position unchanged; table cell text changed

*WPS Office (web) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C06/p13.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Header picture, table and floating picture match

**Editing** (UI verdict: Editable): Selecting the header floating picture and moving it left with the arrow key (mouse dragging did not take effect this time), and double-clicking the header table cell changes "公开" to "内部"

**Export check** (Preserved): Floating picture position changed; table cell text changed

*LibreOffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p13.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Header in-line picture, right-aligned 2×2 table and top-right floating picture positions match

**Editing** (UI verdict: Partial): The header table cell can be changed to “公开（已改）” and exported; the header picture is rendered as an undraggable part at the end of the paragraph, clicking shows only resize handles, and neither dragging nor cutting can move it

**Export check** (Undecidable): There is no edit/export-ops.docx

*MROffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C06/p13.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Header in-line picture and floating picture are positioned correctly, but the row height of the header 2×2 table is too small and the text touches the top border line

**Editing** (UI verdict: Editable): Double-click to enter the header, drag the floating picture at the top right to the left, and add text in the "Classification" (密级) cell of the header table.

**Export check** (Preserved): Floating picture position changed; table cell text changed

*WordCraft display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p13.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The embedded picture, the right-aligned table and the floating picture at the top right are in consistent positions (the header is shown dimmed). Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Partial): Double-click the header to edit it: drag the floating picture B at the top right to the left and double-click the table cell to change "公开" to "内部"; export keeps the new position and text. After saving, however, the paragraph "浮动图片锚定在本段…" appears twice in the header, and after leaving header editing the header is temporarily not shown on screen.

**Export check** (Preserved): Floating picture position changed; table cell text changed

*GenOffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C06/p13.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Header in-line picture, table and floating picture match

*Euro-Office display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C06/p13.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Header picture, table and floating picture match; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Double-click the header to edit it, drag the floating picture on the right to the left, and click into the header table cell and change "公开" to "内部". The rest of the header is unchanged.

**Export check** (Preserved): Floating picture position changed; table cell text changed

*ONLYOFFICE display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p13.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Header picture, table and floating picture positions match

**Editing** (UI verdict: Editable): Double-click the header and edit the "公开" cell of the header table: succeeded. Dragging the floating picture in the header by -120,30 also worked.

**Export check** (Preserved): Floating picture position changed; table cell text changed

*docx-editor display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p13.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The embedded picture and table are correct, but the floating picture at the top right lands outside the right edge of the page, with only a strip showing.

**Editing** (UI verdict: Editable): set header floating picture hPosition=15cm, vPosition=1.2cm moves the picture, and set /header[6]/tbl[1]/tr[2]/tc[2] text=内部 changes the text of a header table cell

**Export check** (Preserved): Floating picture position changed; table cell text changed

*OfficeCLI display (p17-p18)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![OfficeCLI p17](https://quirekit.github.io/docx-bench/img/officecli/C06/p17.webp)
- ![OfficeCLI p18](https://quirekit.github.io/docx-bench/img/officecli/C06/p18.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Header picture, table and floating picture positions match

**Editing** (UI verdict: Partial): Typing “（改）” in the header table cell “公开” takes effect in display and export, but the top-right floating picture in the header cannot be dragged, and its exported position is unchanged

**Export check** (Partial): Floating picture position unchanged; table cell text changed

*Univer display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C06/p13.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The in-line picture, 2×2 table and floating picture in the header are all not displayed; the round trip preserves object positions, but the left and right cell margins of the header table are lost and text sits against the edge

**Editing** (UI verdict: Unavailable): The in-line picture, 2×2 table and floating picture in the header are all not displayed; double-clicking the header allows only text editing (“Only text editing is supported”)

**Export check** (Not reflected): Floating picture position unchanged; table cell text unchanged

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C06/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C06/reopen/export/p13.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C06/reopen/export-edited/p13.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-06-after.webp)

[← C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) · [C06-07 Header border line and distance from the edge →](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
