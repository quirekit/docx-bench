# C05-03 Section break types

> HTML: https://quirekit.github.io/docx-bench/en/probes/C05-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md

C05 Pages and sections · Common

- **Display check**: Next page, continuous, odd page, even page
- **Edit operation**: Change one section break from next page to continuous, and insert a new odd-page section break.
- **Test file**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Microsoft Word 16.115.2 reference rendering*

- ![Word reference p05](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![Word reference p06](https://quirekit.github.io/docx-bench/img/word/C05/p06.webp)
- ![Word reference p07](https://quirekit.github.io/docx-bench/img/word/C05/p07.webp)
- ![Word reference p08](https://quirekit.github.io/docx-bench/img/word/C05/p08.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Wrong | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | Partial | Preserved | — |
| [MROffice](#mroffice) | Wrong | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Partial | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Pending review | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Section break types are correct; the UI does not show the blank pages added for odd/even page section breaks, same as the Word Print Layout view; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C05/p05.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C05/p06.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C05/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C05/p08.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The continuous section stays on the same page, a blank page 6 is inserted before the odd-page section, section 3 is on page 7 and section 4 on page 8

**Editing** (UI verdict: Partial): Insert → Section Break can newly insert an odd-page section break; the type of an existing section break (next page to continuous) has no entry to change in the section break menu, the right-click menu or Page Setup

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*QuireKit Classic display (p05-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C05/p05.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C05/p06.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C05/p07.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C05/p08.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the "continuous" section break is treated as next page, and section 2 starts on a new page; odd/even page section positions are correct; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): Insert → Break dropdown → odd-page section break is newly inserted successfully (export oddPage); there is no entry to change the type of an existing section break, and Backspace to delete a next-page section break merges paragraphs and makes the previous section lose its page setup, so it cannot be changed to continuous

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*WPS Office (web) display (p05-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C05/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C05/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C05/p07.webp)
- ![WPS Office (web) p08](https://quirekit.github.io/docx-bench/img/kdocs/C05/p08.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: No blank page is inserted: section 3 lands on even page 6 and section 4 on odd page 7; after the round trip Word re-lays out the blank pages, but the last line of a paragraph becomes distributed and the whole document gets line numbers

**Editing** (UI verdict: Partial): There is no "Section break type" entry: removing a paragraph's Text Flow page break can only merge it into the previous section (this section's page setup is lost), and an odd-page section break is achieved through Insert → More Breaks → Manual Break with the Right Page page style

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*LibreOffice display (p05-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p05.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p06.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p07.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The odd-page section break does not insert a blank page: section 3 lands on even page 6 and section 4 on odd page 7, so the document is 1 page shorter than in Word.

**Editing** (UI verdict: Editable): In the Page Setup dialog “Layout” page, the section start was changed to continue on this page (export continuous), and Layout → Breaks inserted an odd-page section break (export oddPage)

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*MROffice display (p05-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C05/p05.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C05/p06.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C05/p07.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Next page, continuous, odd page and even page section breaks are correct, and a blank even page is added before the odd page

**Editing** (UI verdict: Partial): Layout → Breaks → Odd Page inserts an odd-page section break at the end of section 2, and the following text moves to the next odd page (total pages 17→19); Page Setup has no "Section start", so an existing section break cannot be changed from next page to continuous.

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*WordCraft display (p05-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p06.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p08.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The continuous section stays on the same page, a blank page 6 is inserted before the odd-page section, section 3 is on page 7 and section 4 on page 8; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Layout → Breaks → Odd Page can insert a new section break at the end of section 1, and section 2 moves to the next odd page; the existing "next page" section break has no entry to change its type (the Breaks menu can only insert, and File → Page Setup has no visible dialog).

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*GenOffice display (p05-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C05/p05.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C05/p06.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C05/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C05/p08.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Odd-page and even-page section breaks are treated as next page: no blank page is inserted, section 3 lands on even page 6 and section 4 on odd page 7.

*Euro-Office display (p05-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C05/p05.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C05/p06.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C05/p07.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Odd-page and even-page section breaks are treated as next page: no blank page is inserted, section 3 lands on even page 6 and section 4 on odd page 7. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts.

**Editing** (UI verdict: Partial): Layout → Breaks → Insert Section Break → Odd Page can insert a new odd-page section break; an existing section break has no entry to change its type (no "Section start" setting), so changing next page to continuous requires deleting the section break and inserting it again.

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*ONLYOFFICE display (p05-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p06.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p07.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The continuous section stays on the same page, a blank page 6 is inserted before the odd-page section, section 3 is on page 7 and section 4 on page 8

**Editing** (UI verdict: Preserved only): Section break types cannot be changed (page setup has no section type), and "Insert → Break" has only Page break, Section break (next page) and Section break (continuous), with no odd page section break

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*docx-editor display (p05-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p05.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p06.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p07.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p08.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The odd/even section itself falls on the correct odd or even page, but every section break in the document is treated as an odd-page break, adding blank pages before each section (p04, p06, p11, p14, etc.), 27 pages in total.

**Editing** (UI verdict: Editable): set /section[5] type=continuous changes the next page section break of section 1 to continuous, and add --type section --prop type=oddPage inserts a new odd page section break after section 3

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*OfficeCLI display (p04-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C05/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C05/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C05/p06.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C05/p07.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The product page screenshot captures only the lower half of the page, so sections and blank pages cannot be confirmed; the product reports 39 pages in total

**Editing** (UI verdict: Partial): Section start in right-click Section Settings can change the section break type to Continuous, but neither the Insert menu nor the right-click menu has an entry for inserting a section break.

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*Univer display (p05-p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C05/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C05/p06.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C05/p07.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C05/p08.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Section breaks and page breaks cannot be seen on continuous paper, and the odd-page and even-page sections and their blank pages are not reflected; the round trip preserves the four sections and the blank page 6

**Editing** (UI verdict: Unavailable): Continuous view does not show section breaks or page breaks; Insert has only divider/separator/columns and no section break entry, so a next-page break cannot be changed to continuous and an odd-page section break cannot be inserted

**Export check** (Undecidable): Check error: NameError: name '_stype' is not defined

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-03-after.webp)

[← C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md) · [C05-04 Columns →](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
