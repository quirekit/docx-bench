# C05-01 Mixed paper sizes and orientations

> HTML: https://quirekit.github.io/docx-bench/en/probes/C05-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-01/index.md

C05 Pages and sections · Common

- **Display check**: A4 portrait, A4 landscape and B5 are in the same document
- **Edit operation**: Change a landscape section to portrait and change a B5 section to A4
- **Test file**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Microsoft Word 16.115.2 reference rendering*

- ![Word reference p01](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![Word reference p02](https://quirekit.github.io/docx-bench/img/word/C05/p02.webp)
- ![Word reference p03](https://quirekit.github.io/docx-bench/img/word/C05/p03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Pending review | Editable | Preserved | Pending review |
| [JitWord](#jitword) | Missing | Unavailable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three paper sizes and orientations are correct; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C05/p01.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C05/p02.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C05/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three papers and text areas (A4 portrait, A4 landscape, B5 portrait) are correct; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Editable): Page → Orientation changed the landscape section to portrait, and Page → Size changed the B5 section to A4 (applied to the current section)

**Export check** (Preserved): The landscape section is now 11906×16838, and the B5 section is now 11906×16838 (portrait, A4)

*QuireKit Classic display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C05/p01.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C05/p02.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C05/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots (75% zoom, including the landscape page); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): With the cursor in the section, Page → Orientation changes the landscape section to portrait and Paper size changes the B5 section to A4, affecting only this section; in the export both sections are A4 portrait

**Export check** (Preserved): The landscape section is now 11906×16838, and the B5 section is now 11906×16838 (portrait, A4)

*WPS Office (web) display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C05/p01.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C05/p02.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C05/p03.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The three paper sizes and orientations are correct; extra line numbers appear on the left of the pages (the line numbers of C05-07 spread to the whole text); after the round trip the whole text has line numbers, the last lines of paragraphs are distributed, and the paper is unchanged

**Editing** (UI verdict: Editable): Format → Page Style → Page: the landscape section changed to Portrait and the B5 (JIS) section to A4; the pages of each section change accordingly

**Export check** (Preserved): The landscape section is now 11906×16838, and the B5 section is now 11906×16838 (portrait, A4)

*LibreOffice display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p01.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p02.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p03.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three papers and text areas (A4 portrait, A4 landscape, B5 portrait) are correct; an extra text watermark appears on the page (see C05-09); in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Editable): Layout → Orientation changed to portrait and Size changed to A4; the section's exported pgSz is A4 portrait.

**Export check** (Preserved): The landscape section is now 11906×16838, and the B5 section is now 11906×16838 (portrait, A4)

*MROffice display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C05/p01.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C05/p02.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C05/p03.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The three paper sizes and orientations (A4 portrait, A4 landscape, B5) are correct; after the round trip the punctuation compression setting (compressPunctuation) becomes no compression, line-break positions in the body change slightly, and the paper is unchanged

**Editing** (UI verdict: Editable): Layout → Orientation changes the page 2 landscape section to portrait, and Layout → Size changes the page 3 B5 section to A4; each affects only its own section.

**Export check** (Preserved): The landscape section is now 11906×16838, and the B5 section is now 11906×16838 (portrait, A4)

*WordCraft display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p01.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p02.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p03.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three papers and text areas (A4 portrait, A4 landscape, B5 portrait) are correct; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Layout → Orientation changes section 2 from landscape to portrait, and Layout → Size changes section 3 from B5 to A4; each applies only to its own section.

**Export check** (Preserved): The landscape section is now 11906×16838, and the B5 section is now 11906×16838 (portrait, A4)

*GenOffice display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C05/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C05/p02.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C05/p03.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The three paper sizes and orientations (A4 portrait, A4 landscape, B5) are correct; line spacing is too tight (the document grid does not take effect, see C05-05), and every page shows the document background color

*Euro-Office display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C05/p01.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C05/p02.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C05/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three paper sizes and orientations are correct; line spacing is too tight (document grid); judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Layout → Orientation changes the landscape section to portrait; Layout → Size changes the B5 section to A4; both apply only to the section where the cursor is.

**Export check** (Preserved): The landscape section is now 11906×16838, and the B5 section is now 11906×16838 (portrait, A4)

*ONLYOFFICE display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p01.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p02.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p03.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three papers and text areas (A4 portrait, A4 landscape, B5 portrait) are correct; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Editable): In "File → Page setup", with "This section", change the landscape section to portrait and the B5 section to A4 (sizes of the first 4 pages: 794×1123, 794×1123, 794×1123, 794×1123).

**Export check** (Preserved): The landscape section is now 11906×16838, and the B5 section is now 11906×16838 (portrait, A4)

*docx-editor display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p01.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p02.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three paper sizes and orientations are correct (the text watermark spreads to the whole text, see C05-09); in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Editable): set /section[2] orientation=portrait and swapping width and height changes the landscape section to portrait, and set /section[3] pageWidth/pageHeight changes B5 to A4; orientation and paper must be given together with width and height

**Export check** (Preserved): The landscape section is now 11906×16838, and the B5 section is now 11906×16838 (portrait, A4)

*OfficeCLI display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C05/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C05/p02.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C05/p03.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Pending review

**Display and round trip**: The product page screenshot captures only the lower half of each page, so paper and orientation cannot be checked; the three paper sizes are kept in the as-opened export; in the edited export, "【已编辑】" lands at the end of paragraph 3 (the body paragraph on page 1) instead of at the end of the first heading, suspected to be script positioning, pending review

**Editing** (UI verdict: Editable): Right-click Section Settings and change the B5 section width and height to 793.7×1122.5px and the Orientation of the landscape section to Portrait; both pages reflow at the new size.

**Export check** (Preserved): The landscape section is now 11906×16838, and the B5 section is now 11906×16838 (portrait, A4)

*Univer display (p01-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C05/p01.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C05/p02.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C05/p03.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The Word view is one continuous unpaginated sheet; the three paper sizes and orientations (A4 portrait, A4 landscape, B5) are not shown, and the three pages of content run together at the same width; the three paper sizes are kept in the round trip; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export

**Editing** (UI verdict: Unavailable): Continuous single-page view: neither the landscape section nor the B5 section is displayed; Page Setup on the right has only one orientation and paper for the whole document and no sections, so the landscape section cannot be changed to portrait and the B5 section to A4 separately

**Export check** (Not reflected): The landscape section is now 16838×11906, and the B5 section is now 10318×14570, same as the original file

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-01-after.webp)

[← C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md) · [C05-02 Margins and gutter →](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
