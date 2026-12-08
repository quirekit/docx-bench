# C05-05 Document grid

> HTML: https://quirekit.github.io/docx-bench/en/probes/C05-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md

C05 Pages and sections · Common

- **Display check**: 28 characters per line, 22 lines per page
- **Edit operation**: Change characters per line to 30 and lines per page to 24
- **Test file**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C05-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Preserved only | Preserved | Preserved |
| [MROffice](#mroffice) | Deviation | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Preserved | — |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Missing | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Missing | Unavailable | Lost | Lost |
| [docx-editor](#docx-editor) | Deviation | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Missing | Unavailable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Unavailable | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Preserved only | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The grid matches Word; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C05/p09.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The 28-characters-per-line, 22-lines-per-page grid matches Word

**Editing** (UI verdict: Editable): Page → Document Grid: changed characters per line to 30 and lines per page to 24 and applied

**Export check** (Preserved): Converted to 30 characters per line and 24 lines per page

*QuireKit Classic display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C05/p10.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Preserved only): Neither margins, paper nor Page Setup “More settings” has a document grid entry, so it cannot be changed, and the export keeps docGrid

**Export check** (Not reflected): Converted to 28 characters per line and 22 lines per page, same as the original file

*WPS Office (web) display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WPS Office (web) p11](https://quirekit.github.io/docx-bench/img/kdocs/C05/p11.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The 28-characters-per-line character grid is correct, but the line grid does not take effect; line spacing is about half of Word's, and each page holds far more than 22 lines

**Editing** (UI verdict: Editable): In the Page Setup dialog “Document Grid” page, characters per line and lines per page were changed to 30 and 24, and the export has linePitch 531 and charSpace 17367

**Export check** (Preserved): Converted to 30 characters per line and 24 lines per page

*MROffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C05/p09.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Chinese characters are laid out on the 28-characters / 22-lines grid, but Latin text and digits do not fall into the character grid ("28字" and "22行" are squeezed together); there are also spread line numbers

**Editing** (UI verdict: Editable): Format → Page Style → Text Grid changes lines per page to 24 and characters per line to 30; the layout reflows accordingly

**Export check** (Preserved): Converted to 30 characters per line and 24 lines per page

*LibreOffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p09.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Chinese characters are laid out on the 28-characters / 22-lines grid, but Latin text and digits do not fall into the character grid (the title "C05-05", "28字" and "22行" are squeezed together)

**Editing** (UI verdict: Editable): Page Setup → Document Grid (lines and characters): changed characters per line to 30 and lines per page to 24, and character spacing and line spacing reflow accordingly

**Export check** (Preserved): Converted to 30 characters per line and 24 lines per page

*WordCraft display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p10.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The 28-characters-per-line grid matches Word; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Format → Document… → Document Grid: change characters per line to 30 and lines per page to 24; the layout reflows, and the exported docGrid linePitch changes from 579 to 531

**Export check** (Preserved): Converted to 30 characters per line and 24 lines per page

*GenOffice display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C05/p10.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The document grid does not take effect: character spacing and line spacing follow ordinary layout, and characters are not divided evenly into 28 per line and 22 lines per page

*Euro-Office display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C05/p09.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The document grid does not take effect: character spacing and line spacing both follow ordinary layout, and each line holds far more than 28 characters; round trip: the document grid (28 characters per line, 22 lines per page) is lost

**Editing** (UI verdict: Unavailable): The document grid is not displayed; Layout → Margins → Custom Margins and other page setup have no document grid setting (characters per line, lines per page), so it cannot be changed

**Export check** (Not reflected): The exported section has no docGrid.

*ONLYOFFICE display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p09.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p10.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p10.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Lines per page and line spacing are close to Word, but the character grid does not take effect, and the 28 characters per line are squeezed into about 70% of the text area width on the left

**Editing** (UI verdict: Preserved only): "File → Page setup" has only paper, orientation and margins, and no document grid setting (characters per line, lines per page)

**Export check** (Not reflected): Converted to 28 characters per line and 22 lines per page, same as the original file

*docx-editor display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p10.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The document grid does not take effect: line spacing is tightened and character spacing follows ordinary layout

**Editing** (UI verdict: Unavailable): The product’s own HTML preview does not show the document grid (Display dimension is Missing), and it was opened to confirm with no modification made; sections also have no characters-per-line or lines-per-page properties, only the document-level docGrid.linePitch/charSpace

**Export check** (Not reflected): Converted to 28 characters per line and 22 lines per page, same as the original file

*OfficeCLI display (p15)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C05/p15.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The document grid lays out one character per line; the title and body become a single column, and the grid page grows from 1 page to about 24 pages

**Editing** (UI verdict: Unavailable): The document grid section is laid out with one character per line; the section settings have only columns, page size, orientation, margins and start page number, with no characters per line or lines per page

**Export check** (Not reflected): Converted to 28 characters per line and 22 lines per page, same as the original file

*Univer display (p10-p33)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C05/p10.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C05/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C05/p12.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C05/p13.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Grid line spacing of about 29 pt matches Word, but the character grid does not take effect, and 28 characters per line are squeezed into about two thirds of the text-area width on the left; the text-area margins also do not follow this section’s settings; the grid is preserved in the round trip

**Editing** (UI verdict: Preserved only): Grid line spacing is displayed correctly but the character grid does not take effect; the “Page Setup” panel on the right has only orientation, paper and margins and no document grid, so characters per line and lines per page cannot be changed

**Export check** (Not reflected): Converted to 28 characters per line and 22 lines per page, same as the original file

*JitWord display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C05/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-05-after.webp)

[← C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) · [C05-06 Page border →](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
