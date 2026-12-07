# C10-07 Mail merge field

> HTML: https://quirekit.github.io/docx-bench/en/probes/C10-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md

C10 Fields and references · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Toggle between field codes and field results, and change the merge field name
- **Test file**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C10-07.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Preserved only | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Partial | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Wrong | — | Partial | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Damaged | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | — | Preserved | Preserved |
| [Univer](#univer) | Correct | — | Preserved | Preserved |
| [JitWord](#jitword) | Wrong | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C10/p07.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Merge fields are shown correctly; paragraph spacing is slightly larger.

**Editing** (UI verdict: Preserved only): Double-clicking a mail merge field shows only "Field Information"; the field code is read-only and the field name cannot be changed, and the view has no way to switch between field codes and field results.

*QuireKit Classic display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C10/p07.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-07-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: MERGEFIELD is shown as the field name in guillemets; the bold "域代码示例：" is not shown (not a checkpoint); the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: After the round trip, the salutation changes from "先生" to "女".

*LibreOffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p07.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p07.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: MERGEFIELD is shown as the field name in guillemets; the bold "域代码示例" is not shown

*MROffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C10/p07.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Chinese characters in merge field names are missing; «收件人» and the like are shown as garbled text or blank. After the round trip, the salutation "先生" becomes "女".

*WordCraft display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p07.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p07.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Merge fields are shown with guillemets, and the indent and right-aligned signature are correct. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

*GenOffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C10/p07.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C10/p07.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p07.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Damaged): Pressing Alt+F9 shows field codes (MERGEFIELD occurrences 1 → 6), but after changing "金额" to "总额" in the code and pressing Alt+F9 again, the whole merge field becomes plain text "总额", and that MERGEFIELD disappears from the export

*docx-editor display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p07.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Paragraph spacing is slightly larger

*OfficeCLI display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C10/p07.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Bold on the Chinese labels is not displayed (not a checkpoint)

*Univer display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C10/p07.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The IF field code in the salutation line leaks as “«收件人»«性别» = “女” “女士” “先生” 先生：” (Word shows “«收件人»先生：”); it leaks the same way after the round trip, and MERGEFIELD is frozen into static text

*JitWord display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p03.webp)

[← C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md) · [C10-08 Index →](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
