# C17-04 Theme

> HTML: https://quirekit.github.io/docx-bench/en/probes/C17-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C17-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md

C17 Document-level settings · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Switch the document theme or theme colors, and the body changes accordingly
- **Test file**: [documents/probes/docx/C17-文档级设置.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C17-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Pending review | Pending review |
| [QuireKit Classic](#classic) | Correct | — | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | — | Preserved | Pending review |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [MROffice](#mroffice) | Deviation | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Deviation | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Partial | Pending review |
| [docx-editor](#docx-editor) | Correct | — | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | — | Preserved | Preserved |
| [Univer](#univer) | Correct | — | Preserved | Preserved |
| [JitWord](#jitword) | Correct | — | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: In the interface, the theme heading font, Verdana body text and KaiTi, and the six accent colors are all correct (the body font falls back in the PDF)

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C17/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme accent color, hyperlink color and the heading/body theme fonts are all correct; the Chinese KaiTi and HeiTi are font substitution

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C17/p04.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Pending review

**Display and round trip**: Theme accent color, hyperlink color, Georgia/Verdana and the HeiTi/KaiTi theme fonts are correct, but the Chinese in the accent color line is not bold; round trip: the document is protected, so there is no export after editing

*WPS Office (web) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C17/p04.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Theme colors and theme fonts are correct (the Chinese KaiTi is font substitution); after the round trip the character spacing of the first paragraph changes slightly

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p04.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme accent color, hyperlink color and the Latin theme fonts (Georgia/Verdana) are correct, but the East Asian theme font does not take effect: the Chinese in headings and body does not use HeiTi/KaiTi, and the Chinese in the accent color line is not bold

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C17/p04.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Theme colors and Georgia/Verdana are correct; the Chinese KaiTi is font substitution; round trip: theme colors and theme fonts are kept

*WordCraft display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C17/p04.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme accent color, hyperlink color and Georgia/Verdana are correct, but the Chinese in the accent color line is not bold; the Chinese in the body does not use KaiTi (font substitution: shown in a sans-serif font); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C17/p04.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Theme colors and Georgia/Verdana are correct; the Chinese is not shown in KaiTi and the heading does not use HeiTi (font substitution)

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C17/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Pending review

**Display and round trip**: Theme colors and Georgia/Verdana are correct; the Chinese KaiTi is font substitution; round trip: the HeiTi and KaiTi in the theme are lost, and the Chinese no longer uses KaiTi

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p04.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p04.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors and Georgia/Verdana are correct; the Chinese KaiTi is font substitution; the theme is kept in the export

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p04.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors are correct, but theme fonts do not take effect: the Latin text in the body is in a serif font instead of Verdana, the accent color line is not bold, and line spacing is too tight

*OfficeCLI display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C17/p04.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors and Georgia/Verdana are correct; the Chinese KaiTi is shown in a sans-serif font, recorded as font substitution; the exported theme part is the same as the original

*Univer display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C17/p04.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Theme colors, Georgia/Verdana and bold accent color are correct; the Chinese HeiTi/KaiTi are font substitution; the exported theme part is the same, but the theme font and theme color references in the body are changed to direct font and color values

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C17/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C17/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export-edited/p01.webp)

[← C17-03 Document properties and custom properties](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
