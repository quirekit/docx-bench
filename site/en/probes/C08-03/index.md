# C08-03 Positioning base

> HTML: https://quirekit.github.io/docx-bench/en/probes/C08-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md

C08 Pictures and drawing · Ordinary

- **Display check**: Relative to page, margin, column, paragraph, character
- **Edit operation**: Change the positioning reference and offset of a floating box
- **Test file**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C08-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Damaged | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Wrong | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | — | Partial | — |
| [MROffice](#mroffice) | Wrong | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Wrong | — | Preserved | — |
| [GenOffice](#genoffice) | Wrong | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | — | Preserved | Preserved |
| [Univer](#univer) | Wrong | — | Partial | Partial |
| [JitWord](#jitword) | Wrong | — | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The five positioning references are correct; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C08/p04.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C08/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The positions of the five boxes are correct, and the body text makes way for each box; but the first line "排版引…擎需要" of the paragraph holding the right-column anchored box stays at the bottom of the left column, and a gap is left according to the position of the right-column box

**Editing** (UI verdict: Damaged): The text box can be dragged to change its horizontal offset, but there is no entry for the positioning base. Choosing "Move with text" on a text box positioned relative to the page makes DOCX export fail with an error (move-with-text cannot be relative to the page on both axes).

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C08/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the box centered relative to the column is misplaced into the left column and overlaps the paragraph-positioned box; the two-column continuous section starts on a new page; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C08/p03.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C08/p04.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The column frame is misplaced and overlaps the paragraph frame, and the text inside the character frame is not displayed; after the round trip the column frame is misplaced

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p03.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p03.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Positioning relative to page, margin and paragraph is correct, but the two text boxes relative to column and relative to character do not make way for the body text and sit directly on the text (Word: square wrapping)

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C08/p03.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The text box centered relative to the column does not land at the top of the right column but overlaps the text box positioned relative to the paragraph; the second line of text in several text boxes is cut off; the position and wrapping of the character-positioned box differ

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p03.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two-column section is laid out as only the left column, and the box centered relative to the column drops to the bottom of the page; the boxes relative to the paragraph and relative to the character overlap the body text over a large area; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C08/p03.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The text box centered relative to the column is misplaced to the left and overlaps the text box positioned relative to the paragraph; the other positioning bases are correct

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C08/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The box centered relative to the column is misplaced to the left and overlaps the paragraph-positioned box; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p03.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The position and wrapping of the five boxes match Word

**Editing** (UI verdict: Preserved only): After selecting the floating text box, the “More” menu has no picture/shape properties and no position dialog, so the positioning base and offset cannot be changed

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The box relative to the margin moves to the upper part of the page, the boxes relative to the column and paragraph are placed into the left column, and the box relative to the page goes outside the left edge of the page and is clipped

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C08/p03.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The box relative to the margin moves to the upper-right corner of the page, the boxes positioned by column and character are not placed at their anchor positions, the character box drops to after the paragraph, and the two-column layout does not place boxes by column either; after export the position of each box is offset

*Univer display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C08/p03.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C08/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p03.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: None of the five text boxes is positioned by its reference: the box relative to the margin lands on the C08-02 body text, the four boxes relative to page, column, paragraph and character press on the later part of this probe and the content of C08-06 and C08-07, and the two-column section is shown as a single column; after export, the box relative to the bottom right of the margin moves to the top left corner of the page

*JitWord display (p02-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p02.webp)

[← C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) · [C08-04 Crop, rotate and flip →](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
