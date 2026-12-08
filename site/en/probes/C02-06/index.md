# C02-06 Paragraph borders and shading

> HTML: https://quirekit.github.io/docx-bench/en/probes/C02-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md

C02 Paragraph · Common

- **Display check**: Adjacent paragraphs with the same border are merged into one frame
- **Edit operation**: Change the paragraph border line style and color, and change the shading color
- **Test file**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C02-06.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Preserved only | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Partial | — |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Wrong | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Partial | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Wrong | Partial | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C02/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Format Settings → Borders and Shading: after changing the line style to dashed and the color to green and clicking the four borders, and changing the shading to light yellow, the display changes accordingly

**Export check** (Preserved): Border line style changed, color changed, shading color changed

*QuireKit Classic display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C02/p06.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-06-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Preserved only): The Home, Page and Insert tabs, the paragraph panel on the right and the right-click menu have no paragraph border and shading entry, so they cannot be changed; export keeps the original settings.

**Export check** (Not reflected): Border line style not changed, color not changed, shading color not changed

*WPS Office (web) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C02/p06.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The red and blue boxes touch with no gap

**Editing** (UI verdict: Editable): Home → Borders/Shading drop-down: choose double line for "Style" and #00b050 for "Color", and yellow for paragraph shading; exported border is double, 00B050, shading FFFF00.

**Export check** (Preserved): Border line style changed, color changed, shading color changed

*MROffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C02/p06.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Display is correct; after the round trip only part of the horizontal line between paragraphs remains (the line between paragraphs 1 and 2 is lost)

**Editing** (UI verdict: Editable): Format → Paragraph → Border changes the red border to a blue dashed line, and the Area page changes the shading to light yellow

**Export check** (Preserved): Border line style changed, color changed, shading color changed

*LibreOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p06.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p06.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Same-border paragraphs merge, and different colors and different indents each form their own box, correctly; the between line (between) in the second group of paragraphs is not shown.

**Editing** (UI verdict: Editable): Home → Borders drop-down → Borders and Shading: change the borders of the three paragraphs to orange double lines and the shading to purple; export is an orange double line; the double line is drawn as a single line in the interface.

**Export check** (Preserved): Border line style changed, color changed, shading color changed

*WordCraft display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p06.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Three paragraphs with the same border are correctly merged into one frame; the line between paragraphs is not displayed; two paragraphs with different indents are merged into one stepped frame, while Word frames them separately; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Format → Borders and Shading… (Paragraph border page): the red-bordered paragraph is changed to dashed and the color to green; Home → Paragraph Shading dropdown changes the shading of the three paragraphs with a line between to yellow; all take effect and are preserved (the ribbon paragraph border dropdown has only border positions, and line style and color must be changed from the menu bar dialog)

**Export check** (Preserved): Border line style changed, color changed, shading color changed

*GenOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C02/p06.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Same-border merging is correct; between adjacent paragraphs with different red and blue borders there is no gap, and the bottom edge of the red box is not drawn but replaced by the top edge of the blue box.

*Euro-Office display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C02/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Partial): Right-click → Paragraph Advanced Settings → Borders and Shading: change the red border to a 1.5 pt blue box and the shading to yellow; takes effect. Only weight and color can be chosen, with no line style options (dashed, double, etc.).

**Export check** (Partial): Border line style not changed, color changed, shading color changed

*ONLYOFFICE display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p06.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): Neither the Format menu, the toolbar, the paragraph dialog nor the right-click menu has a paragraph border and shading entry (border and shading buttons appear only in tables), so the line style, color and shading cannot be changed; typing next to it is possible

**Export check** (Not reflected): Border line style not changed, color not changed, shading color not changed

*docx-editor display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p06.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three paragraphs in the same box merge correctly; the three paragraphs with a between line are drawn as three separate boxes, and two paragraphs with different indents have overlapping box lines.

**Editing** (UI verdict: Editable): set paragraph pbdr.top/bottom/left/right=double;6;0070C0 changes the red single-line border to a blue double line, and fill=DEEAF6 changes the shading; if SPACE is not written, the distance between border and text becomes zero, and it must be supplied separately

**Export check** (Preserved): Border line style changed, color changed, shading color changed

*OfficeCLI display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C02/p06.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The gray and light blue shadings are not displayed; the group with a line between paragraphs is correct; two paragraphs with different indents are merged into one irregular frame (correct in the round trip)

**Editing** (UI verdict: Preserved only): Paragraph borders and shading can be preserved, but paragraph settings have no border or shading, and the paragraph handle menu's Colors has only text color and text background color

**Export check** (Not reflected): Border line style not changed, color not changed, shading color not changed

*Univer display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C02/p06.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Partial · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Three paragraphs with the same border are each framed and not merged, and the three shadings (gray, light blue) are not displayed; after the round trip the shading is lost and only the bottom border of the paragraph remains

**Editing** (UI verdict: Partial): "Home → Paragraph border" can change the red-bordered paragraph to dashed, blue, all borders, and the editor shows it correctly, but the export keeps only a dashed bottom border; paragraph shading is not shown and has no entry point

**Export check** (Partial): Border line style changed, color changed, shading color not changed

*JitWord display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p03.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-06-after.webp)

[← C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) · [C02-07 Pagination control →](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
