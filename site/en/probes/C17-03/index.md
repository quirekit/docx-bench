# C17-03 Document properties and custom properties

> HTML: https://quirekit.github.io/docx-bench/en/probes/C17-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C17-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md

C17 Document-level settings · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the document properties and one custom property
- **Test file**: [documents/probes/docx/C17-文档级设置.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C17-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Pending review | Pending review |
| [QuireKit Classic](#classic) | Correct | — | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Pending review |
| [MROffice](#mroffice) | Correct | — | Preserved | Pending review |
| [LibreOffice](#libreoffice) | Deviation | — | Partial | — |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Pending review |
| [docx-editor](#docx-editor) | Correct | — | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | — | Preserved | Preserved |
| [Univer](#univer) | Deviation | — | Partial | Partial |
| [JitWord](#jitword) | Correct | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: Values match, and row height in the UI is normal (the larger row height appears only in the PDF)

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C17/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Field results are displayed correctly; export already includes docProps/app.xml, and Company, Manager, and the core and custom properties are all kept.

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C17/p03.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Pending review

**Display and round trip**: The field results of document properties and custom properties are correct; round trip: the document is protected and there is no export after editing

*WPS Office (web) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C17/p03.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Pending review

**Display and round trip**: 域结果显示正确；导出保留 docProps/core.xml、app.xml（Company、Manager）与自定义属性；12-07 补测：文件为只读强制保护，产品拒绝输入，与 Word 行为一致，编辑导出无从判定，往返-编辑改记待复核

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C17/p03.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The keyword separator is shown as a comma; the export loses the category property, the keyword separator changes, and the custom "页数上限" changes from an integer to a floating-point number

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p03.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p03.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Field results are consistent. Round trip: document properties and custom properties are kept.

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C17/p03.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The field results of document properties and custom properties both match Word; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C17/p03.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Field results match Word.

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C17/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Pending review

**Display and round trip**: Field results and property parts are both kept. Round trip: document properties and custom properties are kept.

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p03.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Field results are correct; core, extended and custom properties are all kept.

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p03.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Field results are correct; the property parts are byte-for-byte identical to the original file.

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C17/p03.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: In the "已审核" row, the value "是" sinks and is cut off by the cell's bottom border; the export loses the author (dc:creator emptied) and Manager properties, while custom properties and Company are kept, and the values on the page are only cached results

*Univer display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C17/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C17/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C17/reopen/export-edited/p03.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Field results are displayed correctly; in the exported core properties only the author "Un-named" remains, while title, subject, keywords, category, company, manager and all custom properties are lost, the fields are flattened into plain text, and the values on the page are only cached results.

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C17/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export-edited/p01.webp)

[← C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md) · [C17-04 Theme →](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
