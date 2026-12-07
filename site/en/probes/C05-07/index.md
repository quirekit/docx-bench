# C05-07 Line numbers

> HTML: https://quirekit.github.io/docx-bench/en/probes/C05-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md

C05 Pages and sections · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Toggle line numbers, and change the line number start value and interval.
- **Test file**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C05-07.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | — | Partial | — |
| [MROffice](#mroffice) | Missing | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Wrong | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Partial | Partial |
| [docx-editor](#docx-editor) | Missing | Unavailable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | — | Preserved | Preserved |
| [Univer](#univer) | Pending review | — | Lost | Lost |
| [JitWord](#jitword) | Missing | — | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line numbers and the suppressed paragraph are handled correctly; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C05/p13.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line numbers count every line, the suppressed paragraph is not counted, and the distance from the body text is consistent

**Editing** (UI verdict: Editable): Page → Line Numbers: first chose “None” to turn line numbers off, then chose “Restart each page” to turn them on, with start at changed to 5 and count by changed to 2

*QuireKit Classic display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C05/p12.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-07-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C05/p13.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Line numbers in this section are correct, but they spread to every page of the document and also count the empty header line; after the round trip every section of the document has line numbers in Word

*LibreOffice display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p11.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C05/reopen/export/p12.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line numbers are not displayed

*MROffice display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C05/p11.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Per-line numbering is correct, and paragraphs with line numbers suppressed are not numbered or counted, matching Word

*WordCraft display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p12.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line numbers are misaligned with the body lines: numbers 1 and 2 are drawn in the top margin, the gap without numbers falls in the preceding paragraph, and the “本段取消行号” paragraph is numbered 14–16 instead; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C05/p12.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Line numbers and the “suppress line numbers” paragraph are handled correctly (line numbers change as lines wrap differently because of different character widths)

*Euro-Office display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C05/p11.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Line numbers and the suppressed paragraph are handled correctly (lines wrap differently because of different character widths); round trip: “suppress line numbers” is lost, and the excluded paragraph also gets line numbers

*ONLYOFFICE display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p11.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p12.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p12.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line numbers are not displayed

**Editing** (UI verdict: Unavailable): Line numbers are not displayed, and Page Setup has no line number option either

*docx-editor display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p12.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line numbers take effect, but the paragraph with line numbers suppressed is also numbered, and the numbers are not aligned with the body lines

*OfficeCLI display (p19)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![OfficeCLI p19](https://quirekit.github.io/docx-bench/img/officecli/C05/p19.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The product page screenshot captures only the lower half of the page, so line numbers cannot be checked; after export the line numbers are lost in Word

*Univer display (p36)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p12.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Line numbers are not displayed; line numbers are preserved in the round trip, but the “suppress line numbers” paragraph setting is lost, and the 3 lines of that paragraph are also counted in the numbering

*JitWord display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export/p12.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export-edited/p12.webp)

[← C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) · [C05-08 Page vertical alignment →](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
