# C07-08 Floating tables and text wrapping

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-08/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-08/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md

C07 Table · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Drag a floating table to another position; the text wrapping around it changes accordingly
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-08.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Wrong | Unavailable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Partial | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | — | Preserved | Preserved |
| [Univer](#univer) | Correct | — | Preserved | Preserved |
| [JitWord](#jitword) | Wrong | — | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Floating and wrapping are correct; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![WPS Office (desktop) p12](https://quirekit.github.io/docx-bench/img/wps/C07/p12.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Wrong · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Both floating tables are shown as ordinary tables on their own lines, the first is not on the right, and the body text does not wrap

**Editing** (UI verdict: Unavailable): The floating table displays as an inline table on the left and body text does not wrap around it; changing horizontal alignment via "Table Settings → Layout" does not change the view, and it cannot be dragged to position either.

*QuireKit Classic display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C07/p11.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-08-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![WPS Office (web) p11](https://quirekit.github.io/docx-bench/img/kdocs/C07/p11.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Display is correct; after the round trip the second table shifts right and the wrapping position changes

*LibreOffice display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p11.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p11.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The position and body text wrapping of the two floating tables match Word

*MROffice display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C07/p11.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The position and wrapping of the two floating tables are correct; after the round trip only the line break positions change

*WordCraft display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p11.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The position and wrapping of the two floating tables match Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C07/p11.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The position and text wrapping of the two floating tables match Word (line breaks differ because of different character widths)

*Euro-Office display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C07/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The position and wrapping of the two floating tables match Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p11.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The position and body text wrapping of the two floating tables match Word

**Editing** (UI verdict: Preserved only): Dragging the handle at the top-left of the table ("Select entire table") to try to move the floating table gives a displacement relative to the page of 0,0; the handle can only select the whole table, and there is no other entry for moving or positioning (no table properties)

*docx-editor display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p11.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-08-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The position and body text wrapping of the two floating tables match Word (line spacing too tight)

*OfficeCLI display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C07/p13.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The first table is right-aligned and the second left-aligned, and text wrapping matches Word

*Univer display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C07/p11.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two floating tables become ordinary tables on their own lines, the first moves from the right to the left, and the body text does not wrap; the export keeps the floating position and wrapping

*JitWord display (p04-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)

[← C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) · [C07-09 Border conflicts and cell shading →](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
