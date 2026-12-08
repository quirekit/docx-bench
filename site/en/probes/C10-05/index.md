# C10-05 Date and document property fields

> HTML: https://quirekit.github.io/docx-bench/en/probes/C10-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md

C10 Fields and references · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Update the date field; after changing the document properties, update the property fields
- **Test file**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C10-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [MROffice](#mroffice) | Deviation | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Partial | — |
| [WordCraft](#wordcraft) | Wrong | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Partial | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Partial | Partial |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | — | Preserved | Preserved |
| [Univer](#univer) | Correct | — | Preserved | Preserved |
| [JitWord](#jitword) | Correct | — | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Font substitution in the field code column. Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C10/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Field results and formatting are correct; table row height is slightly larger and the field code column does not use a monospaced font (font substitution); round trip refreshes only the time fields.

**Editing** (UI verdict: Editable): Double-clicking the DATE field and using "Update this field" in "Edit field" refreshes the date, and double-clicking the TITLE field and changing the property value updates the field result accordingly.

*QuireKit Classic display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C10/p05.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Field results and formatting are correct; the bold of the Chinese header is not shown and the field code column does not use a monospaced font (not checkpoints). Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Date-time formats, document properties and DOCVARIABLE are correct, but FILENAME lacks the extension (shows "C10-域与引用"; Word shows "C10-域与引用.docx"); bold in the table header is not displayed

*MROffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C10/p05.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: 域结果与格式正确；文件名域显示截图时打开的副本名“benchui-C10-350000.docx”（测试环境所致，不计）；关键词分隔符显示为“,”（Word 为“;”）；往返后关键词属性分隔符由“;”变为“,”

*LibreOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p05.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p05.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Chinese characters in the field results are missing: the date is shown as "2026 12 6" without the year/month/day characters, the subject property is only "DOCX", and the Chinese in the file name is lost.

*WordCraft display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p05.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Field results and formatting are correct; the time field is refreshed to the current time and is not counted as a difference. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

*GenOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C10/p05.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Font substitution in the field code column. Round trip: document variables are lost, and DOCVARIABLE keeps only the cached result.

*Euro-Office display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C10/p05.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C10/reopen/export/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Round trip refreshes only the time fields; round trip: document variables are lost, and DOCVARIABLE keeps only the cached result.

*ONLYOFFICE display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p05.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export/p05.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export-edited/p05.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip refreshes only the time fields.

**Editing** (UI verdict: Preserved only): Right-clicking the date field result has no "Update Field", and the File menu has no document properties entry, so the date cannot be refreshed and properties cannot be changed and then updated in the property field; typing next to it works (not in the menu: File → Properties).

*docx-editor display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p05.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The field code column does not use a monospaced font (font substitution); round trip refreshes only the time fields.

*OfficeCLI display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C10/p05.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Field results and formatting are correct; the field code column does not use a monospaced font (font substitution), and the bold of the Chinese header is not shown (not a checkpoint); round trip refreshes only the time fields.

*Univer display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C10/p05.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Date, time format and property field results are correct; after the round trip the display is the same, but all fields are frozen into static text, and the time field no longer refreshes (stays at 21:45)

*JitWord display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C10/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p03.webp)

[← C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md) · [C10-06 Calculation fields and IF fields →](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
