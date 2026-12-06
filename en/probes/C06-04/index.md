# C06-04 Page number format and restart

> HTML: https://quirekit.github.io/docx-bench/en/probes/C06-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md

C06 Headers, footers and page numbers · Common

- **Display check**: Roman numeral front matter, body starting from 1, “- 1 -” style
- **Edit operation**: Change the page number format from Roman numerals to Arabic numerals and change the start page number
- **Test file**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Microsoft Word 16.115.2 reference rendering*

- ![Word reference p07](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![Word reference p08](https://quirekit.github.io/docx-bench/img/word/C06/p08.webp)
- ![Word reference p09](https://quirekit.github.io/docx-bench/img/word/C06/p09.webp)
- ![Word reference p10](https://quirekit.github.io/docx-bench/img/word/C06/p10.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Preserved only | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Damaged | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Damaged | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page number format and restart are correct; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C06/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C06/p08.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C06/p09.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C06/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Front matter I, II; body - 1 -, - 2 -

**Editing** (UI verdict: Preserved only): Page numbers are displayed correctly, but changing the number format and start number in “Page → Page number” has no effect, and the position options are all unavailable.

**Export check** (Not reflected): Front matter section format upperRoman→upperRoman, start page number [1, 1]→[1, 1]

*QuireKit Classic display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C06/p07.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C06/p08.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C06/p09.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C06/p10.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Damaged): The page number dialog can change this section to 1,2,3 starting at 3, but after applying “this section” the next section’s “restart at 1” is cleared (the body becomes 5, 6), and the footer is also converted into a text box; the next section has to be set again and the page number mistakenly inserted into the header deleted

**Export check** (Preserved): Front matter section format upperRoman→decimal, start page number [1, 1]→[3, 1]

*WPS Office (web) display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C06/p07.webp)
- ![WPS Office (web) p08](https://quirekit.github.io/docx-bench/img/kdocs/C06/p08.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C06/p09.webp)
- ![WPS Office (web) p10](https://quirekit.github.io/docx-bench/img/kdocs/C06/p10.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Page number format and restart are correct; after the round trip the body of front-matter page 2 is distributed-aligned, and the page numbers are unchanged

**Editing** (UI verdict: Editable): Format → Page Style → Page changes the page number format from I, II, III to 1, 2, 3; Format → Paragraph → Text Flow changes the start page number of the section's first paragraph to 3, and the footer shows 3

**Export check** (Preserved): Front matter section format upperRoman→decimal, start page number [1, 1]→[3, 1]

*LibreOffice display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p07.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p08.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p09.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p10.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Front matter footer I, II; the body restarts from "- 1 -"

**Editing** (UI verdict: Damaged): In the section 1 footer, use Header and Footer → Page Number → Format Page Numbers… to change the number format from I, II, III to 1, 2, 3 and set the start number to 5; the dialog completes. After the change, however, saving the document fails (invalid sectionStoryGraph), and exporting with this item alone also fails.

**Export check** (Undecidable): There is no edit/export-ops.docx

*MROffice display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C06/p07.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C06/p08.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C06/p09.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C06/p10.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Roman numeral front matter and the body’s “- 1 -” style starting from 1 are correct

**Editing** (UI verdict: Editable): Insert → Page Number → Format Page Numbers: changing Roman numerals to 1, 2, 3 and the start number to 3, the footer shows 3 immediately

**Export check** (Preserved): Front matter section format upperRoman→decimal, start page number [1, 1]→[3, 1]

*WordCraft display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p08.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p09.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p10.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Front matter I, II and body - 1 -, - 2 - are correct; but "前言第" and "正文第" are left at the end of the previous page, and the body text on the next page starts at "2 页：…" (pages 7 and 9 are short pages, with the footer right after the body text); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Header & Footer → Page Number → Format Page Numbers: changed the number format from I, II, III to 1, 2, 3 and the start at to 3; the export is pgNumType start=3 (the original Roman page numbers are shown as 1 in normal view)

**Export check** (Preserved): Front matter section format upperRoman→decimal, start page number [1, 1]→[3, 1]

*GenOffice display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C06/p08.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C06/p09.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C06/p10.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Roman numeral front matter, the “- 1 -” style and the body’s restart are correct

*Euro-Office display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C06/p07.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C06/p08.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C06/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C06/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Roman numerals, the “- 1 -” style and restart are correct; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Header & Footer → Page Number → Page Numbering: changed the front-matter section number format from I, II to 1, 2 and Start at to 5, and the footer shows 5, 6

**Export check** (Preserved): Front matter section format upperRoman→decimal, start page number [1, 1]→[5, 1]

*ONLYOFFICE display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p07.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p08.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p10.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Roman numerals, the “- 1 -” style and restart are correct

**Editing** (UI verdict: Preserved only): The header and footer “Options” has only insert page number/total pages/section pages, different first page, different odd and even pages, link to previous, and header and footer distance, with no page number format or start-at setting

**Export check** (Not reflected): Front matter section format upperRoman→upperRoman, start page number [1, 1]→[1, 1]

*docx-editor display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p07.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p08.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p09.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p10.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Front matter page numbers are shown as 9, 10, 11 instead of I, II, and the body shows "- 12 -" and "- 13 -"; both the Roman numerals and the restart fail

**Editing** (UI verdict: Editable): set /section[5] pageNumFmt=decimal changes Roman numeral page numbers to Arabic numerals, and set /section[6] pageStart=5 changes the start page number

**Export check** (Preserved): Front matter section format upperRoman→decimal, start page number [1, 1]→[1, 5]

*OfficeCLI display (p09-p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C06/p09.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C06/p10.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C06/p11.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C06/p12.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Roman numerals, the “- 1 -” style and restart are correct

**Editing** (UI verdict: Partial): Right-click Section Settings and change the start page number to 3: takes effect; but the Page number drop-down on the Header and Footer tab has only current page/total pages/update field, with no page number format.

**Export check** (Partial): Front matter section format upperRoman→upperRoman, start page number [1, 1]→[3, 1]

*Univer display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C06/p07.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C06/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C06/p09.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C06/p10.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The Roman numeral page numbers of the front matter and the “- 1 -” style page numbers are both not displayed; preserved in the round trip

**Editing** (UI verdict: Unavailable): Continuous view does not paginate and does not show page numbers; Insert has no page number entry, footer editing says “Page number fields cannot be edited”, and the page number format or start number cannot be changed

**Export check** (Not reflected): Front matter section format upperRoman→upperRoman, start page number [1, 1]→[1, 1]

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-04-after.webp)

[← C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) · [C06-05 Page X of Y →](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
