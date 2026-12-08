# C06-02 Different odd and even

> HTML: https://quirekit.github.io/docx-bench/en/probes/C06-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md

C06 Headers, footers and page numbers · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the odd-page and even-page footers separately
- **Test file**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C06-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Odd/even headers and footers are correct. Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C06/p03.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C06/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Headers, footers and page numbers right-aligned on odd pages and left-aligned on even pages are correct.

**Editing** (UI verdict: Editable): Double-click the footer and edit the odd-page and even-page footer text separately; both footers take effect.

**Export check** (Preserved): Odd-page footer edited; even-page footer edited.

*QuireKit Classic display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C06/p03.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C06/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): After entering footer editing, the odd-page and even-page footers were changed separately, and the export saves each

**Export check** (Preserved): Odd-page footer edited; even-page footer edited.

*WPS Office (web) display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C06/p03.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C06/p04.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Odd-page headers and footers are right-aligned and even-page ones left-aligned, and page numbers 1 and 2 are correct.

**Editing** (UI verdict: Editable): Double-clicking the odd-page and even-page footers and appending text at the end of each line; when exported alone, both footer2 (odd pages) and footer1 (even pages) carry the new text

**Export check** (Undecidable): There is no edit/export-ops.docx

*MROffice display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C06/p03.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C06/p04.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Odd/even headers and footers are correct.

**Editing** (UI verdict: Editable): Clicking the odd-page (Right Page Footer) and even-page (Left Page Footer) footers directly and inserting text in each does not affect the other

**Export check** (Preserved): Odd-page footer edited; even-page footer edited.

*LibreOffice display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p03.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p04.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Odd/even headers, footers and alignment are correct.

**Editing** (UI verdict: Editable): Double-click the footer and add text to the odd-page footer and the even-page footer separately; both footers take effect.

**Export check** (Preserved): Odd-page footer edited; even-page footer edited.

*WordCraft display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p03.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p04.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Headers, footers and page numbers right-aligned on odd pages and left-aligned on even pages are correct; likewise the character "第" is left at the end of the previous page, so page 2 body text lacks "第" (page 1 is a short page and the footer follows the body text closely). Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Partial): Double-click the footer and add text to the odd-page and even-page footers; both are kept on export. After editing and leaving, however, that footer no longer shows on screen, and when switching to the other footer in header/footer mode, input lands elsewhere; header/footer mode must be closed first and then double-click again.

**Export check** (Preserved): Odd-page footer edited; even-page footer edited.

*GenOffice display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C06/p04.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Odd/even headers, footers and alignment are correct.

*Euro-Office display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C06/p03.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C06/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Odd/even headers and footers are correct. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts.

**Editing** (UI verdict: Editable): Entered the footer and appended text at the end of the odd-page footer and the even-page footer separately; both footers keep their own text

**Export check** (Preserved): Odd-page footer edited; even-page footer edited.

*ONLYOFFICE display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p03.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p04.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Odd/even headers, footers and page numbers are correct.

**Editing** (UI verdict: Editable): Double-clicking the odd-page footer and the even-page footer and typing text in each (odd page succeeded, even page succeeded)

**Export check** (Preserved): Odd-page footer edited; even-page footer edited.

*docx-editor display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p03.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Odd/even headers and footers alternate correctly, but there is an extra blank page before the section and page numbers do not start at 1 (shown as page 3/4/5).

**Editing** (UI verdict: Editable): set the text of the text run in /footer[5] (odd pages) and /footer[12] (even pages); the page number field is kept

**Export check** (Preserved): Odd-page footer edited; even-page footer edited.

*OfficeCLI display (p03-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C06/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C06/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C06/p05.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Odd/even headers, footers and page numbers are correct.

**Editing** (UI verdict: Editable): Double-click the footer to edit it and type text in the odd-page footer and the even-page footer separately; display and export (odd edited / even edited) are both correct.

**Export check** (Preserved): Odd-page footer edited; even-page footer edited.

*Univer display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C06/p03.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C06/p04.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Only the first section header is shown at the top of the paper and the last section footer at the bottom; the odd/even headers, footers and page numbers of this section are not shown. Kept on round trip.

**Editing** (UI verdict: Unavailable): Continuous view shows only one header layer and one footer layer for the whole document (from the last section), neither the odd-page nor the even-page footer is displayed, and they cannot be changed separately

**Export check** (Not reflected): Odd-page footer not edited; even-page footer not edited.

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-02-after.webp)

[← C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) · [C06-03 Link to previous section and unlink →](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
