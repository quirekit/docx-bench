# C10-02 Caption

> HTML: https://quirekit.github.io/docx-bench/en/probes/C10-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md

C10 Fields and references · Common

- **Display check**: Figure 1-1 and Table 2-3 are numbered by chapter.
- **Edit operation**: Insert a new caption; later caption numbers update
- **Test file**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C10-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Preserved only | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | Partial | Lost | — |
| [MROffice](#mroffice) | Correct | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Partial | Preserved | Preserved |
| [Univer](#univer) | Correct | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Preserved only | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C10/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Figure 1-1 and Tables 2-1 to 2-3 are numbered correctly; paragraph spacing is slightly larger.

**Editing** (UI verdict: Editable): In the table, insert a new "表" caption via "Insert → Reference → Caption"; the following table captions are numbered up by one in turn.

**Export check** (Preserved): "表" captions 3→4; numbers [1, 2, 3, 4]

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C10/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Figure 1-1 and Tables 2-1 to 2-3 are numbered correctly by chapter. Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Preserved only): Neither the Insert tab (including overflow items), the right-click menu nor the Efficiency tab has a caption entry, and the built-in browser clipboard is unavailable so a caption cannot be copied; the exported SEQ field is preserved

**Export check** (Not reflected): Captions 4→4, no new caption

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: Partial · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: The caption chapter number is displayed as “Error: Reference source not found”; after the round trip Word shows “错误!文档中没有指定样式的文字”

**Editing** (UI verdict: Partial): Insert → Caption (category "Table", numbered by level-1 chapter) inserts "表 2-2: 新增表格", and later captions shift to 2-3, 2-4; but the STYLEREF chapter number of the original captions shows Error: Reference source not found, and after setting chapter numbering the original captions gain an extra "2-"; the new caption is left-aligned and uses a colon separator, inconsistent with the original caption format

**Export check** (Partial): "表" captions 3→4; numbers [1, 2, 3, 4]; a caption shows the wrong text 图 Error: Reference s

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p02.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Figure 1-1 and Tables 2-1 to 2-3 are numbered correctly by chapter.

**Editing** (UI verdict: Partial): References → Insert Caption can insert a "表" caption above the table, and the following captions shift accordingly (the original 表 2-3 becomes 表 2-4); but "Include chapter number" in the dialog cannot be checked (it prompts to enable heading numbering first), so the new caption can only be "表 3 新增表", exported as SEQ 表 \* Arabic with no chapter number.

**Export check** (Preserved): "表" captions 3→4; numbers [1, 2, 3, 4]

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C10/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Partial): References → Insert Caption has only the built-in labels Figure/Table/Equation, and inserting gives English Table 1, which does not connect to the document's "表" numbering (a new label needs Chinese to be typed, not verified this round); after copying an existing caption and select-all F9 to update fields, the following captions correctly shift to 表 2-3 and 2-4.

**Export check** (Preserved): "表" captions 3→4; numbers [1, 2, 3, 4]

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Figure 1-1 and Tables 2-1 to 2-3 are numbered correctly by chapter. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Editable): With the cursor at the end of the heading "2.1 示例表格" → Insert → Caption…: label "表" chosen, caption text entered and inserted, the new caption is "表 2-1 新增题注", the following three captions automatically change to 2-2, 2-3, 2-4, and the REF result referencing the table caption changes to "表 2-4" accordingly; exported as STYLEREF+SEQ fields, with correct result values

**Export check** (Partial): "表" captions 3→4; numbers [21, 2, 3, 4]; the numbers are not consecutive or are duplicated, and the following numbers are not advanced

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C10/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C10/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Right-click table → Insert Caption: add the label "表", position before, check include chapter number, and insert "表 2-2 新增清单"; the two table captions after it renumber automatically to 2-3 and 2-4.

**Export check** (Preserved): "表" captions 3→4; numbers [1, 2, 3, 4]

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): Neither the Insert menu nor the right-click menu has a "Caption" entry, so a new caption cannot be inserted, and there is no update field to refresh the later numbers; typing next to it is possible (not in the menu: Insert → Caption)

**Export check** (Not reflected): Captions 4→4, no new caption

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): After add paragraph style=a3, add --type field styleref/seq builds a new caption "图 X-Y"; refresh (no Word, HTML fallback) does not compute SEQ/STYLEREF, the new caption shows "«1»-1", and the original "图 1-1" is not advanced to 1-2

**Export check** (Partial): "图" captions 1→2; numbers [1, 1]; the numbers are not consecutive or are duplicated, and the following numbers are not advanced

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C10/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Figure 1-1 and Tables 2-1 to 2-3 are numbered correctly; the spacing between the title and the table is slightly tight.

**Editing** (UI verdict: Preserved only): Captions are displayed and preserved, but neither the Insert tab nor right-click has an insert caption entry, and the numbers are static text

**Export check** (Not reflected): Captions 4→4, no new caption

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C10/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Preserved only · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Figure 1-1 and Tables 2-1 to 2-3 are numbered correctly. After the round trip it looks the same in Word, but the STYLEREF/SEQ caption fields are flattened into static text.

**Editing** (UI verdict: Preserved only): Captions are displayed correctly but are static text; Insert has only table of contents, quote (block quote) and similar, with no insert caption entry, so a new caption cannot be inserted with numbering continued

**Export check** (Not reflected): Captions 4→4, no new caption

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C10/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C10/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-02-after.webp)

[← C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) · [C10-03 Cross-reference →](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
