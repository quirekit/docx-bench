# C17-01 Restrict editing and read-only recommended

> HTML: https://quirekit.github.io/docx-bench/en/probes/C17-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C17-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md

C17 Document-level settings · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Per Restrict Editing settings: restricted regions cannot be edited; the restriction can be removed when permitted
- **Test file**: [documents/probes/docx/C17-文档级设置.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C17-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Pending review | Pending review |
| [QuireKit Classic](#classic) | Correct | — | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Pending review |
| [LibreOffice](#libreoffice) | Correct | — | Partial | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Partial | Pending review |
| [docx-editor](#docx-editor) | Correct | — | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | — | Preserved | Preserved |
| [Univer](#univer) | Missing | — | Preserved | Preserved |
| [JitWord](#jitword) | Missing | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: On opening, a "recommend read-only" prompt is asked, the editable exception regions are marked with yellow brackets, and the page content is identical; round trip: WPS opens it read-only with restricted editing, and no round trip was done.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C17/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page content matches, and the exception regions are highlighted; the export keeps documentProtection, writeProtection recommended and the exception regions; the edited export did not write “【已编辑】”, that is, the first paragraph is blocked by read-only protection and the rest is unchanged; the open prompt is behavior and cannot be checked from screenshots

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C17/p01.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Pending review

**Display and round trip**: Page content matches; opening enters “document protection mode”, and the exception regions are highlighted and editable; round trip: the document is protected and cannot be edited, so there is no export after editing

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C17/p01.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Page content matches; the export loses read-only recommended (writeProtection recommended) and adds a “marked as final” custom property

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p01.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p01.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page content matches, and the exception regions are highlighted; typing is rejected during editing, so read-only protection is respected; the as-opened and edited exports are both byte-identical to the original file, keeping documentProtection, read-only recommended, core/extended properties (Company/Manager), theme fonts and compatibility mode

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C17/p01.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Page content matches; round trip: restricted editing, read-only recommended and exception region settings are all preserved

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C17/p01.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page content matches, and the exception regions are marked with yellow highlight (the cursor at the paragraph end is an interface marker); the open prompt and read-only restriction are behavior and cannot be checked from screenshots; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C17/p01.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Page content matches (protected state and read-only recommended prompt cannot be judged from the rendered output)

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C17/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Pending review

**Display and round trip**: Page content matches; protection and read-only recommended settings are both preserved; round trip: restricted editing and exception regions are preserved, and “recommend opening read-only” is lost

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p01.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p01.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page content matches; the export keeps the protection, read-only recommended and exception regions; the edited export did not write “【已编辑】”, the first paragraph is blocked by read-only protection, and the rest is unchanged

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p01.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page content matches; the as-opened export is identical to the original file part by part; the edit command reported an error because of the document’s read-only protection and did not write “【已编辑】”, so the edited export matches the as-opened export

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C17/p01.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page content matches, and the exception regions are marked with a blue underline (treated as an interface marker), but the interface does not treat it as read-only; the export keeps the protection, read-only recommended and exception regions; editing was not blocked by read-only protection, and “【已编辑】” was written and appears only at the end of the first paragraph heading

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C17/p01.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Page content matches, but the interface does not treat it as read-only: the edit command wrote “【已编辑】” into the protected first paragraph heading; the export loses documentProtection, writeProtection and the exception regions; in the edited export “【已编辑】” appears only at the end of the first paragraph heading; the Word view is non-paginated continuous paper, and the slices do not correspond to real pages

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C17/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export-edited/p01.webp)

[← C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md) · [C17-02 Compatibility mode →](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
