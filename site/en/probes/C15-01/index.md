# C15-01 Content controls

> HTML: https://quirekit.github.io/docx-bench/en/probes/C15-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C15-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md

C15 Controls and objects · Common

- **Display check**: Plain text, rich text, drop-down list, date, check box
- **Edit operation**: Type in a plain text control, choose a drop-down item, choose a date, and check a check box.
- **Test file**: [documents/probes/docx/C15-控件与对象.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C15-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Preserved | Preserved |
| [MROffice](#mroffice) | Deviation | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Preserved | — |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Deviation | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Preserved only | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The interface matches Word (the checked box glyph falls back to a square character similar to "図"); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C15/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The content of all five controls is there, and the check box is shown as ☒/☐ as in Word; but "可含加粗" is not shown as bold; the bold mark is there, but the synthetic bold stroke is too thin (0.44px) and looks regular; the same in the old version, not a regression

**Editing** (UI verdict: Partial): The plain-text control accepts input, clicking the drop-down list control lets you choose “选项三” in the control panel, and clicking the check box checks it, but the date control panel says imported date settings cannot be modified yet, so no date can be chosen.

**Export check** (Partial): Reflected 3/4: text, drop-down item, check box.

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C15/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The content of the six kinds of controls is correct, but the control title labels are always displayed on the page and cover the body text; "可含加粗" is not bold; the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes

**Editing** (UI verdict: Editable): Type in the plain text control, choose "选项三" from the drop-down, choose 18 March in the date picker and click to check the check box; export takes all of them.

**Export check** (Preserved): Reflected 4/4: text, drop-down item, date, check box.

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C15/p01.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C15/edit/C15-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The content of all five controls is there; "可含加粗" in the rich text is not shown as bold, and the check box is drawn as a small colored icon instead of the ☒/☐ characters; the as-opened export is byte-for-byte identical to the original, and "【已编辑】" appears only at the end of the first heading line

**Editing** (UI verdict: Partial): Typed at the end of the plain-text control, chose “选项三” in the drop-down list, chose “北区” in the combo box, changed the date control to 20 March, and clicked the unchecked check box to check it; all display correctly, and the sdt values of the first four are correct in the export; but the checked check box exports w14:checked=1 with an empty sdtContent, and ☒ is written outside the control as ordinary text

**Export check** (Partial): Reflected 3/4: text, drop-down item, date; export defect: check box content is empty.

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C15/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C15/edit/C15-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 五种控件内容都在，复选框 ☒/☐ 正确（字符略小）；但格式文本中的“可含加粗”在界面中未显示加粗；控件灰色底纹为编辑器字段标记，不计

**Editing** (UI verdict: Editable): Type in the plain text control, choose "选项三" in the drop-down list, choose 20 March in the date picker, and click to check the check box; export keeps all of them.

**Export check** (Preserved): Reflected 4/4: text, drop-down item, date, check box.

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C15/edit/C15-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 与 Word 一致，“可含加粗”加粗显示（复选框字符略小）

**Editing** (UI verdict: Editable): Typed xy in the plain-text control; opened the drop-down arrow and chose 选项三; the date control opened a calendar and 20 March was chosen; clicking the check box checked it; the export updates the sdt content, fullDate and checked

**Export check** (Preserved): Reflected 4/4: text, drop-down item, date, check box.

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C15/edit/C15-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The content of the five controls, "may contain bold" and red text are all correct; the check box ☒/☐ characters are clearly too small (font substitution); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): The check box can be checked with a click, and export is w14:checked=1; text can be typed in the plain text control, but after export that w:sdt disappears and only plain text remains; the drop-down list and date control are shown as plain text, and neither click nor right-click gives an option list or date picker.

**Export check** (Partial): Reflected 1/4: check box; export defect: plain text.

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C15/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word (check box character slightly smaller)

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C15/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word (check box character slightly smaller); judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Type text in the plain text control; click the arrow of the drop-down control and choose "选项三"; the date control pops up a calendar and 20 March 2026 is chosen; clicking the two check boxes checks and unchecks them. All take effect.

**Export check** (Preserved): Reflected 4/4: text, drop-down item, date, check box.

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/edit/C15-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Editable): Typing in the plain-text control succeeds; the drop-down list succeeds by choosing “选项三” through the “▾” beside the control; the date control succeeds by choosing the 20th through the calendar button; clicking the unchecked check box makes it checked

**Export check** (Partial): Reflected 3/4: text, drop-down item, date; export defect: check box content is empty.

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The content of all five controls is there, but "可含加粗" in the rich text is not shown as bold; the check box character is slightly small; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Editable): set sdt text types into the plain text control, text=选项三 selects a drop-down item, date.fullDate together with text sets the date (setting only fullDate leaves the displayed text unchanged), and checked=true checks the check box (☐→☒)

**Export check** (Preserved): Reflected 4/4: text, drop-down item, date, check box.

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C15/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C15/edit/C15-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The content of all five controls is there; "可含加粗" in the rich text is not shown as bold, and the check box character is small; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Editable): Typed text in the plain-text control, chose “选项三” in the drop-down list, chose “北区” in the combo box, chose the 20th in the date control and checked the check box; display and exported sdt values are all correct

**Export check** (Preserved): Reflected 4/4: text, drop-down item, date, check box.

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C15/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C15/edit/C15-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Preserved only · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Display matches Word (the check box character is slightly smaller); the export flattens all content controls into plain text, so the appearance in Word is unchanged but the controls are lost; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading; the Word view is continuous unpaginated paper, so the slices do not correspond to real pages

**Editing** (UI verdict: Preserved only): The content controls are displayed correctly but have been flattened to ordinary text: clicking the check box, drop-down items and date does nothing, and only the plain text one can be typed in; the export contains no w:sdt

**Export check** (Not reflected): There is no content control (w:sdt) in the export; the controls were rewritten as plain text.

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C15/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C15/edit/C15-01-after.webp)

[← C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) · [C15-02 Repeating section content control →](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
