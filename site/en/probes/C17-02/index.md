# C17-02 Compatibility mode

> HTML: https://quirekit.github.io/docx-bench/en/probes/C17-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C17-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md

C17 Document-level settings · Ordinary

- **Display check**: Layout under Word 2003 compatibility settings
- **Edit operation**: Edit a table in a compatibility-mode document; the layout rules do not change.
- **Test file**: [documents/probes/docx/C17-文档级设置.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C17-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Pending review | Pending review |
| [QuireKit Classic](#classic) | Correct | — | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | — | Preserved | Pending review |
| [LibreOffice](#libreoffice) | Correct | — | Partial | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | — | Partial | Pending review |
| [docx-editor](#docx-editor) | Correct | — | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | — | Preserved | Preserved |
| [Univer](#univer) | Deviation | — | Preserved | Preserved |
| [JitWord](#jitword) | Correct | — | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: In the interface, table row height and paragraph spacing match Word (doubled row height and paragraph spacing appear only in the PDF)

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C17/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Underlined trailing spaces, unstretched manual line breaks and table row heights all match Word

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C17/p02.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Pending review

**Display and round trip**: Underlined trailing spaces and unstretched manual line breaks are correct, but table row heights are slightly taller than in Word; round trip: the document is protected, so there is no export after editing

*WPS Office (web) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C17/p02.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Display matches Word; the export loses the spaceForUL, doNotLeaveBackslashAlone and useFELayout compatibility options, with no visible change in appearance in Word

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p02.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p02.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Underlined trailing spaces, unstretched manual line breaks and table row heights match Word; the export keeps compatibilityMode 11 and the compatibility options

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C17/p02.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Table row heights match Word, and the underline on trailing spaces is slightly shorter; round trip: compatibility mode 11 and all compatibility options are preserved

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C17/p02.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Underlined trailing spaces, unstretched manual line breaks and table row heights all match Word; the spell-check wavy line under “ulTrailSpace” is an interface marker; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C17/p02.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Table row heights are not adjusted by the compatibility rule (adjustLineHeightInTable), and each row is about 15% shorter than in Word

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C17/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Pending review

**Display and round trip**: Table row heights are not aligned to the grid by the compatibility rules and are shorter than in Word; round trip: compatibility mode changes from 11 to 15, and the table row height compatibility option is lost

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p02.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p02.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Underlined trailing spaces, unstretched manual line breaks and table row heights match Word; the export keeps the compatibility settings intact

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p02.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word (table row height slightly tight); the compatibility settings are fully kept in the export

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C17/p02.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The line before the manual line break is stretched to both edges (doNotExpandShiftReturn does not take effect); the underlined trailing spaces and the table row height are correct; the exported compatibility settings are fully kept.

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C17/p02.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Underlined trailing spaces and unstretched manual line breaks are correct, and table row heights are slightly larger (part of the overall line spacing difference); the export keeps the compatibility mode and compatibility options intact

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C17/p01.webp)

[← C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md) · [C17-03 Document properties and custom properties →](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
