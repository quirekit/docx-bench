# C16-01 Right-to-left paragraphs and tables

> HTML: https://quirekit.github.io/docx-bench/en/probes/C16-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C16-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md

C16 Internationalization · Rare

- **Display check**: Looks the same as in Word
- **Edit operation**: Type text in the Arabic paragraph and change the paragraph direction to left-to-right.
- **Test file**: [documents/probes/docx/C16-国际化.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C16-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Wrong | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Partial | — |
| [MROffice](#mroffice) | Deviation | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | — | Partial | Partial |
| [docx-editor](#docx-editor) | Wrong | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | — | Preserved | Preserved |
| [Univer](#univer) | Wrong | — | Partial | Partial |
| [JitWord](#jitword) | Wrong | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the interface, Arabic text joins correctly and paragraph and table directions are correct (broken letters appear only in the PDF); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C16/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The RTL paragraph is only right-aligned: the full stop goes to the right end, and the order of "Word 2016/120/2026" in the Arabic text is wrong; in the RTL table, the first cell "المنتج" is still at the far left, and the column order is not reversed

**Editing** (UI verdict: Editable): Type "جديد" in the Arabic paragraph, then change it to left-to-right via "Format → Paragraph → Text Direction"; the paragraph is laid out left-aligned accordingly.

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C16/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C16/edit/C16-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C16/edit/C16-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: RTL paragraph right alignment, joined Arabic letters, the direction of numbers and English, and the RTL table column order all match Word; the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C16/p01.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Display is correct; after the round trip the table cell "1 第一列" becomes "第一列 1"

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p01.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C16/reopen/export/p01.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: RTL paragraph direction, full stop position, the order of numbers and English in the Arabic text, and the table column order are all correct; the table cell "1 第一列" is shown as "第一列 1" (the cell paragraph is not laid out as RTL); the as-opened export is byte-for-byte identical to the original, and "【已编辑】" appears only at the end of the first heading line

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C16/p01.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Right-to-left paragraphs and table column order are correct, but in the RTL table cell "1 第一列" is shown as "第一列 1", with the number and text order reversed

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p01.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: RTL paragraph right alignment, joined Arabic letters, the order of the mixed line "Word 2016/120/2026", the RTL table column order and "1 第一列" all match Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C16/p01.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: In the mixed line, "Word 2016" displays as "2016 Word"; the right-to-left table's column order is reversed (first column at the far left), and the order of "第一列 1" inside the cell is reversed

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C16/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: In the mixed line, "Word 2016" displays as "2016 Word"; the first column of the RTL table is at the far left, and the order of "第一列 1" inside the cell is reversed; round trip: right-to-left paragraphs are preserved, the table's right-to-left direction is lost, and the column order is reversed

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p01.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p01.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p01.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Arabic letters are not joined and overlap each other (first paragraph and mixed line), and the order of Arabic letters in the table is reversed; paragraph direction and table direction are correct; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Editable): Typing "جديد" in the Arabic paragraph succeeds; "Format → Left-to-right text" changes the paragraph direction to left-to-right (paragraph dialog Direction: Right-to-left → Left-to-right).

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C16/edit/C16-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C16/edit/C16-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Paragraph and table directions are correct, but the table cell "1 第一列" displays as "第一列 1" and row height is larger; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C16/p01.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The RTL paragraph is shown left-aligned, and the word order of the Hebrew and the mixed line is scrambled; the first column of the RTL table is at the far left; after the round trip the paragraphs are correct, but the right-to-left table setting is lost and the first column moves to the far left; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C16/p01.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p01.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The RTL paragraph is shown left-aligned, the full stop is at the right end, and the order of the mixed line "Word 2016/120/2026" is wrong; the first column of the RTL table is at the far left; the export loses all bidi/rtl/bidiVisual, and after the round trip both paragraphs and tables become left to right; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph; the Word view is continuous unpaginated paper, so slices do not correspond to real pages

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C16/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export-edited/p01.webp)

[← C15-05 Embedded fonts](https://quirekit.github.io/docx-bench/en/probes/C15-05/index.md) · [C16-02 Mixed CJK, Latin and Arabic text →](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
