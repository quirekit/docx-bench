# C15-02 Repeating section content control

> HTML: https://quirekit.github.io/docx-bench/en/probes/C15-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C15-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md

C15 Controls and objects · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Add an item in the repeating section.
- **Test file**: [documents/probes/docx/C15-控件与对象.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C15-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [MROffice](#mroffice) | Deviation | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Partial | Partial |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Missing | — | Preserved | Preserved |
| [Univer](#univer) | Deviation | — | Preserved | Preserved |
| [JitWord](#jitword) | Correct | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The interface matches Word, and table row height is compact (the larger row height appears only in the PDF); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C15/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The repeating-section table content is correct, and the header “姓名/职责” is outlined and bold

**Editing** (UI verdict: Partial): There is no "+" entry to add a repeating item, and "More table operations" has only "Row content control properties"; the only way is to use the table's "Insert a row after row 4" to add an ordinary row, and the new row does not belong to the repeating section.

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C15/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three repeating-section rows and the table are correct; bold Chinese in the table header is not shown (not a check point); the export lowers compatibility mode to 14 (Word 2010); when reopened in Word, the last line of justified paragraphs, spacing and line wrapping between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced after text reflows with the columns; these changes are not counted against individual probes

*WPS Office (web) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C15/p02.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word (row height slightly tighter)

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p02.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The repeating-section table content is correct, but bold in the header “姓名/职责” is not shown

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C15/p02.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word (row height slightly larger)

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p02.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three member rows of the repeating-section table and the bold header match Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C15/p02.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C15/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Matches Word; round trip: the table content is there, but the repeating section content control is lost

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p02.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export/p02.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export-edited/p02.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word

**Editing** (UI verdict: Preserved only): There is no "+" add button beside the last row and no dedicated entry for repeating sections; "Insert row below" in the table right-click menu is grayed out (message: the table target is no longer valid), so a new repeating item cannot be added

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Only the header row is shown; the three member rows in the repeating section (成员一 to 成员三) are all missing; the bold of the header "姓名/职责" is not shown either.

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C15/p02.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The repeating-section table content is correct, but bold in the header “姓名/职责” is not shown

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C15/p02.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Table content and bold header are correct; the export loses the repeating section content control, and the table becomes an ordinary table

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C15/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

[← C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) · [C15-03 Legacy form fields →](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
