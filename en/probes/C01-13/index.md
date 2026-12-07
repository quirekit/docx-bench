# C01-13 Theme fonts and theme colors

> HTML: https://quirekit.github.io/docx-bench/en/probes/C01-13/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-13/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md

C01 Character formatting · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change theme-colored text to another theme color and the theme font to another theme font
- **Test file**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C01-13.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Partial | Partial |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | — | Preserved | Preserved |
| [Univer](#univer) | Correct | — | Preserved | Preserved |
| [JitWord](#jitword) | Correct | — | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors are correct; font substitution; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C01/p14.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors are correct; font substitution: the theme font "等线 Light" is missing, and English falls back to a serif Times-like glyph

**Editing** (UI verdict: Partial): Font color and font can only be chosen from fixed colors/fonts: changed to blue and Noto Serif (宋体), but neither the color palette nor the font list has theme colors or theme fonts, so it cannot be changed to another theme color or theme font.

*QuireKit Classic display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C01/p13.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-13-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-13-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors are correct; the theme heading font is substituted; the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes

*WPS Office (web) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C01/p13.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Theme colors are correct; font substitution

*LibreOffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p13.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors are correct; font substitution: the theme font "等线 Light" is shown as a sans-serif glyph of regular weight

*MROffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C01/p13.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Theme colors are correct; font substitution: the Chinese of the theme heading font is shown as a HeiTi-like font and the Western text as sans-serif

*WordCraft display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p13.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors are correct; font substitution: the theme font "等线 Light" is missing, Chinese falls back to a 宋体-like font and English to a sans-serif glyph; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C01/p13.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Theme colors are correct; font substitution: the Chinese of the theme heading font falls back to a 宋体-like font and the English is sans-serif

*Euro-Office display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C01/p13.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Theme colors are correct; font substitution: Chinese falls back to a 宋体-like font; round trip: theme colors are kept, the theme Chinese font is lost, and the glyphs of Chinese headings change

*ONLYOFFICE display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p13.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p13.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p13.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors are correct; font substitution: the theme font "等线 Light" falls back to a sans-serif glyph

**Editing** (UI verdict: Partial): The theme color is changed to Accent 2 through Theme Colors in the font color; the font list has no "+Headings/+Body" theme font items, so only a specific font can be chosen

*docx-editor display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p13.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-13-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-13-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors are correct, the theme heading font is not resolved, and the preview directly shows Times New Roman

*OfficeCLI display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C01/p13.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme colors are correct; font substitution: the theme font "等线 Light" falls back to a sans-serif glyph

*Univer display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C01/p13.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Theme fonts and theme colors are displayed correctly; the export writes theme references as fixed colors and fonts, and the look in Word is unchanged

*JitWord display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

[← C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) · [C02-01 Alignment →](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
