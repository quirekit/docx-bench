# C06-05 Page X of Y

> HTML: https://quirekit.github.io/docx-bench/en/probes/C06-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md

C06 Headers, footers and page numbers · Common

- **Display check**: PAGE, NUMPAGES, SECTIONPAGES
- **Edit operation**: Insert "第 X 页 共 Y 页" in the footer.
- **Test file**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C06-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Preserved only | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Wrong | Damaged | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Preserved only | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: PAGE, NUMPAGES, SECTIONPAGES are correct; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WPS Office (desktop) p11](https://quirekit.github.io/docx-bench/img/wps/C06/p11.webp)
- ![WPS Office (desktop) p12](https://quirekit.github.io/docx-bench/img/wps/C06/p12.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: "Page 3/4 of 14; this section has 2 pages" is correct

**Editing** (UI verdict: Preserved only): The "第 x 页共 y 页" footer is shown correctly, but when editing the footer, clicking the ribbon exits the footer, the page number position is unavailable, and page number or total pages fields cannot be inserted in the footer.

**Export check** (Not reflected): "第 X 页 共 Y 页" 2→2 places, PAGE fields 2→2, NUMPAGES fields 2→2

*QuireKit Classic display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C06/p11.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C06/p12.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): In footer editing state the page number menu is unavailable, so PAGE/NUMPAGES cannot be inserted at the cursor; only the “第 1 页 共 x 页” preset in the page number dialog can be used, which moves the whole existing footer as a page number and does not allow free insertion

**Export check** (Preserved): "第 X 页 共 Y 页" 2→4 places, PAGE fields 2→4, NUMPAGES fields 2→4

*WPS Office (web) display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WPS Office (web) p11](https://quirekit.github.io/docx-bench/img/kdocs/C06/p11.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C06/p12.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: PAGE, NUMPAGES, SECTIONPAGES are correct

**Editing** (UI verdict: Editable): Start a new line in the footer and insert "第 X 页 共 Y 页" with Insert → Field → Page Number / Page Count; it shows page 3 of 14.

**Export check** (Preserved): "第 X 页 共 Y 页" 2→3 places, PAGE fields 2→3, NUMPAGES fields 2→3

*LibreOffice display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p11.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p12.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: PAGE and NUMPAGES are correct (page 3/4 of 14 pages), but SECTIONPAGES shows 14, where Word shows "this section has 2 pages"

**Editing** (UI verdict: Damaged): Press Enter in the footer and type "第 ", then Page Number → Insert Page Number and Page Number → Total Pages; the page shows "第 9页 共 14页". Saving afterwards, however, reports "Save conflict / Collaboration state must be reconciled", and exporting with this item alone also fails.

**Export check** (Undecidable): There is no edit/export-ops.docx

*MROffice display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C06/p11.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C06/p12.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: PAGE, NUMPAGES, SECTIONPAGES are correct

**Editing** (UI verdict: Preserved only): The existing PAGE/NUMPAGES/SECTIONPAGES footer is displayed correctly; Insert → Page number → "第 X 页，共 Y 页" inserts nothing when clicked in either the body or the footer, and the saved XML has no new field either

**Export check** (Not reflected): "第 X 页 共 Y 页" 2→2 places, PAGE fields 2→2, NUMPAGES fields 2→2

*WordCraft display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p11.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p12.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: "Page 3/4 of 14; this section has 2 pages" is correct; but the character "第" is left at the end of page 11, and the body text on the next page lacks "第"; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Double-click the footer, type text at the end and insert fields with Header and Footer → Page Number → Current Position, Total Pages, giving "第3页 共14页"; after each insertion the view jumps to another page.

**Export check** (Preserved): "第 X 页 共 Y 页" 2→3 places, PAGE fields 2→3, NUMPAGES fields 2→3

*GenOffice display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C06/p12.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: PAGE, NUMPAGES, SECTIONPAGES are correct

*Euro-Office display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C06/p11.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C06/p12.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: PAGE, NUMPAGES, SECTIONPAGES are correct; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Insert → Header and Footer → Edit Footer, start a new line in the footer and type "第 ", then Header and Footer → Page Number → Current Position inserts a page number, then type " 页 共 " and insert "Number of Pages", giving "第 X 页 共 Y 页"

**Export check** (Preserved): "第 X 页 共 Y 页" 2→3 places, PAGE fields 2→3, NUMPAGES fields 2→3

*ONLYOFFICE display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p11.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p12.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: PAGE, NUMPAGES, SECTIONPAGES are correct

**Editing** (UI verdict: Editable): On the page 12 footer, start a new line and type "第 ", " 页 共 " and " 页", inserting fields between them with the footer "Options → Insert current page number / Insert total page count"; the result shows "第 4 页 共 14 页".

**Export check** (Preserved): "第 X 页 共 Y 页" 2→3 places, PAGE fields 2→3, NUMPAGES fields 2→3

*docx-editor display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p11.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p12.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All three fields take effect, but because page numbers do not restart and there are extra blank pages, it shows "page 14/15/16 of 20", while Word shows "page 3/4 of 14"

**Editing** (UI verdict: Editable): add a footer paragraph, then add --type field fieldType=page / numpages and text runs to build "第 X 页 共 Y 页"

**Export check** (Preserved): "第 X 页 共 Y 页" 2→3 places, PAGE fields 2→3, NUMPAGES fields 2→3

*OfficeCLI display (p14-p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C06/p14.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C06/p15.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C06/p16.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: PAGE, NUMPAGES, SECTIONPAGES are correct

**Editing** (UI verdict: Partial): Page number in the Header & Footer tab can insert Current page and shows 3, but typing after inserting the field and inserting Total pages land in the wrong place, giving “第 3 页 页 共 14”

**Export check** (Partial): "第 X 页 共 Y 页" 2→2 places, PAGE fields 2→3, NUMPAGES fields 2→3; fields were added but do not form a complete "第 X 页 共 Y 页"

*Univer display (p11-p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C06/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C06/p12.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: A footer containing PAGE, NUMPAGES and SECTIONPAGES is not shown. Kept on round trip.

**Editing** (UI verdict: Unavailable): The footer can only edit plain text (it says “Only text editing is supported, page number fields cannot be edited”), and Insert has no page number/page count fields either, so “第 X 页 共 Y 页” cannot be inserted

**Export check** (Not reflected): "第 X 页 共 Y 页" 2→2 places, PAGE fields 2→2, NUMPAGES fields 2→2

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-05-after.webp)

[← C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) · [C06-06 Pictures, tables and floating objects in headers →](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
