# C08-08 Text box and linked text boxes

> HTML: https://quirekit.github.io/docx-bench/en/probes/C08-08/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-08/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md

C08 Pictures and drawing · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Type text in the text box and change the text box border.
- **Test file**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C08-08.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Lost | — |
| [MROffice](#mroffice) | Wrong | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Wrong | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Editable | Lost | Lost |
| [docx-editor](#docx-editor) | Wrong | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Partial | Partial | Partial |
| [JitWord](#jitword) | Wrong | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the interface, floating and linked text boxes are correct, and the last line of the second linked box is complete (clipping appears only in the PDF); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C08/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Square wrapping of the floating text box is correct and linked text boxes flow on correctly; line spacing inside the box is tighter than Word's (document grid, not downgraded)

**Editing** (UI verdict: Editable): "Edit text" types text into the text box, and "Shape outline" changes the border color; the result is correct.

**Export check** (Preserved): Text boxes 4→4; text changes 1, border changes 1

*QuireKit Classic display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C08/p08.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-08-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; floating, linked and borderless text boxes are all correct, and the first paragraph "浮动文本框" in the box is not bold; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Type "已编辑" in the floating text box and change the border to red 3 pt in the properties panel; export is FF0000 and w=38100.

**Export check** (Preserved): Text boxes 4→4; text changes 1, border changes 1

*WPS Office (web) display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C08/p09.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-08-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: Display is correct; after export the link is broken in Word and the second box is empty

**Editing** (UI verdict: Editable): Type "（已改）" at the end of the floating text box; after selecting with Esc, right-click → Line changes to a red 0.1 cm border.

**Export check** (Preserved): Text boxes 4→4; text changes 1, border changes 1

*LibreOffice display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p08.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p07.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-08-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The floating text box position is correct, but the two linked text boxes are stacked vertically instead of side by side, and the second box's text overflows the border onto the paragraph below; the borderless text box lands below the note text; bold on the first paragraph in the box is not displayed

**Editing** (UI verdict: Partial): After selecting the text box border, the shape outline changed to red, and the export ln is FF0000; when explored on its own, clicking text inside the box can enter the text box for typing, but in the full run four clicks on the text in the box all put the cursor in the wrapping body text (once text was typed into the body), so typing in the box is unstable, and the export did not get the new text in the box

**Export check** (Partial): Text boxes 4→4; text changes 0, border changes 1

*MROffice display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C08/p08.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-08-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Floating text box and linked text boxes flow on correctly

**Editing** (UI verdict: Editable): Double-click to enter the linked text box and type; the overflow continues in the right box. Select the text box and change the color and 3 pt weight with Shape Format → Shape Outline.

**Export check** (Preserved): Text boxes 4→4; text changes 1, border changes 1

*WordCraft display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p08.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-08-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The floating text box is correct; linked text boxes do not flow on, the second box moves below the first and is empty; the borderless text box falls below the note text; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): After selecting the floating text box, the shape outline can be changed to red and is preserved on export; clicking or double-clicking the text in the text box cannot put the cursor into the text box, typed characters fall into the body text, and the text in the text box cannot be edited

**Export check** (Partial): Text boxes 4→4; text changes 0, border changes 1

*GenOffice display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C08/p08.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Linked text boxes do not flow: the second box is empty, and the text of the first box overflows and is cut off

*Euro-Office display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C08/p08.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Editable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Linked text boxes do not flow: the second box is empty and the text of the first box overflows; round trip: the text box link is lost, the second box is empty, and the text of the first box is cut off

**Editing** (UI verdict: Editable): Type "新增文字" at the end of the second paragraph of the floating text box; with the text box still selected, change the border to 3 pt red in the shape settings on the right.

**Export check** (Preserved): Text boxes 4→4; text changes 1, border changes 1

*ONLYOFFICE display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p08.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p08.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p08.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-08-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The floating text box is correct, but linked text boxes do not flow on: the text in the left box is truncated and the right box is empty

**Editing** (UI verdict: Partial): Typing in the text box "链接文本框的文字…" succeeds; the text box has no border setting entry.

**Export check** (Partial): Text boxes 4→4; text changes 1, border changes 0

*docx-editor display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p08.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-08-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The floating text box is correct, but linked text boxes do not flow on and the text overflows the left box, and the borderless text box is placed on the same line as the note text

**Editing** (UI verdict: Editable): add run types text into the floating text box (/body/textbox[14]), and set line.color/line.style/line.width changes it to a red 1.5 pt dashed border

**Export check** (Preserved): Text boxes 4→4; text changes 1, border changes 1

*OfficeCLI display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C08/p08.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-08-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The floating text box extends past the text area to the right edge of the page, linked text boxes do not flow on and the text overflows the left box, and the borderless text box sits on top of the body text; after export the floating text box extends past the text area

**Editing** (UI verdict: Partial): The Format Shape tab changes the border of the floating text box to red, and the export keeps it; "【已改】" typed by double-clicking the text box is shown in the UI but lost in the export

**Export check** (Partial): Text boxes 4→4; text changes 0, border changes 1

*Univer display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C08/p09.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p08.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-08-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The floating text box is not displayed; linked text boxes do not flow on, the left box grows tall to hold all the text, and the right box is empty and placed below; the borderless text box is correct; after export the floating text box moves to the left, the text in the left box is truncated and the right box is empty

**Editing** (UI verdict: Partial): Text can be typed in the linked text box and is kept on export; selecting the text box shows only handles, and the right-click menu has no border entry either, so the text box border cannot be changed.

**Export check** (Partial): Text boxes 4→4; text changes 1, border changes 0

*JitWord display (p04-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p05.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p05.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-08-after.webp)

[← C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) · [C08-09 SmartArt →](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
