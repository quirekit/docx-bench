# C08-09 SmartArt

> HTML: https://quirekit.github.io/docx-bench/en/probes/C08-09/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-09/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md

C08 Pictures and drawing · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the text of one SmartArt node and add a node
- **Test file**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C08-09.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Pending review | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Pending review | Preserved only | Pending review | Pending review |
| [WPS Office (web)](#kdocs) | Pending review | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Pending review | — | Pending review | — |
| [MROffice](#mroffice) | Pending review | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Pending review | — | Preserved | — |
| [GenOffice](#genoffice) | Pending review | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Pending review | — | Pending review | — |
| [ONLYOFFICE](#onlyoffice) | Pending review | — | Pending review | Pending review |
| [docx-editor](#docx-editor) | Pending review | Unavailable | Pending review | Pending review |
| [OfficeCLI](#officecli) | Pending review | — | Pending review | Pending review |
| [Univer](#univer) | Pending review | — | Pending review | Pending review |
| [JitWord](#jitword) | Pending review | — | Pending review | Pending review |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Pending review · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![WPS Office (desktop) p11](https://quirekit.github.io/docx-bench/img/wps/C08/p11.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Pending review · Editing: Preserved only · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable

**Editing** (UI verdict: Preserved only): SmartArt can only be selected as a whole; there is no operation toolbar, and double-clicking does not enter text editing or add nodes.

*QuireKit Classic display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C08/p09.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-09-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Pending review · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable; kdocs shows three blue blocks; the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes

*WPS Office (web) display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![WPS Office (web) p10](https://quirekit.github.io/docx-bench/img/kdocs/C08/p10.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable

*LibreOffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p09.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Pending review · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable; the product is also blank

*MROffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C08/p09.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Pending review · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable; the export keeps the diagrams parts, and the page reopened in Word matches the reference page

*WordCraft display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p09.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Pending review · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C08/p09.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable; the product shows three blue blocks; round trip: the SmartArt area on the Word reference page is empty, so it cannot be compared; after export, Word shows three color blocks

*Euro-Office display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C08/p09.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable; round trip: the SmartArt area on the Word reference page is empty, so it cannot be compared

*ONLYOFFICE display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p09.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Pending review · Editing: Unavailable · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable

**Editing** (UI verdict: Unavailable): The SmartArt area has only an empty placeholder box; neither nodes nor text are shown, and node text cannot be changed or nodes added (the SmartArt in the probe has not yet been made in Word, and the Word reference page is also empty; see Display, "Pending review")

*docx-editor display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p09.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-09-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable; the product does not keep the blank height of this area

*OfficeCLI display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C08/p09.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable; after univer export, three shapes "需求、设计、实现" appear in Word

*Univer display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C08/p10.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The SmartArt area on the Word reference page is empty (the probe has not yet been made in Word); undecidable; jitword is also empty in display and export

*JitWord display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

[← C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) · [C08-10 WordArt →](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
