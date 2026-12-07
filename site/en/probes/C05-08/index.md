# C05-08 Page vertical alignment

> HTML: https://quirekit.github.io/docx-bench/en/probes/C05-08/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-08/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md

C05 Pages and sections · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the page vertical alignment from center to top
- **Test file**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C05-08.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Wrong | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Missing | — | Preserved | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Missing | — | Lost | — |
| [ONLYOFFICE](#onlyoffice) | Missing | — | Lost | Lost |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | — | Preserved | Preserved |
| [Univer](#univer) | Pending review | — | Lost | Lost |
| [JitWord](#jitword) | Missing | — | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Vertical center and bottom alignment are correct. Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p14-p15)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C05/p14.webp)
- ![WPS Office (desktop) p15](https://quirekit.github.io/docx-bench/img/wps/C05/p15.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Vertical center and bottom alignment are both correct.

**Editing** (UI verdict: Editable): Page → Vertical Alignment changed the centered section to top-aligned (section properties changed; the centered text area on import is not reflected in the picture)

*QuireKit Classic display (p13-p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C05/p13.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C05/p14.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-08-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the content of the vertically centered page and the bottom-aligned page both stays at the top; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p14-p15)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C05/p14.webp)
- ![WPS Office (web) p15](https://quirekit.github.io/docx-bench/img/kdocs/C05/p15.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The content of both pages is top-aligned and the vertical alignment does not take effect; after the round trip, centering and bottom alignment are restored in Word

*LibreOffice display (p12-p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p12.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p13.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Vertical center and bottom alignment are both correct.

*MROffice display (p12-p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C05/p12.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C05/p13.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Vertical center and bottom alignment are correct.

*WordCraft display (p13-p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p13.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p14.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Vertical center and bottom alignment both take effect; in the interface, the bottoms of these two page frames are cut short, and the bottom-aligned text sits right against the lower page edge. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

*GenOffice display (p13-p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C05/p13.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C05/p14.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: The content of both pages is top-aligned, and page vertical centering and bottom alignment do not take effect; round trip: page vertical centering and bottom alignment are lost, and the content of both pages is top-aligned

*Euro-Office display (p12-p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C05/p12.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C05/p13.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C05/reopen/export/p13.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The content of both pages is top-aligned and the vertical alignment does not take effect; round trip: page vertical centering and bottom alignment are lost

*ONLYOFFICE display (p12-p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p12.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p13.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p13.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p13.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Vertical center and bottom alignment are both correct.

**Editing** (UI verdict: Preserved only): Page Setup has no “Vertical alignment”, so centered cannot be changed to top

*docx-editor display (p13-p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p13.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p14.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-08-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Vertical center and bottom alignment are correct.

*OfficeCLI display (p21-p22)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![OfficeCLI p21](https://quirekit.github.io/docx-bench/img/officecli/C05/p21.webp)
- ![OfficeCLI p22](https://quirekit.github.io/docx-bench/img/officecli/C05/p22.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The product page screenshot captures only the lower half of the page, so it cannot be checked; after export both pages become top-aligned in Word

*Univer display (p36-p37)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p13.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p13.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continuous paper has no pages, so neither vertical centering nor bottom alignment is reflected; the round trip preserves the vertical alignment of both pages

*JitWord display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

[← C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) · [C05-09 Text watermark and picture watermark →](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
