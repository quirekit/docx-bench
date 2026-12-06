# C06-01 Different first page

> HTML: https://quirekit.github.io/docx-bench/en/probes/C06-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md

C06 Headers, footers and page numbers · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the first-page header, then turn off different first page
- **Test file**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C06-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Partial | Preserved | — |
| [MROffice](#mroffice) | Correct | Damaged | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Partial | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: First-page and non-first-page headers are correct; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C06/p01.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C06/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The first page shows “首页页眉” with an empty footer, and page 2 shows “非首页页眉”; headers and footers are dimmed per on-screen editing convention; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Editable): Double-click the header to edit the first-page header text, then clear "Different First Page" in "Header and Footer Options". The result is correct.

**Export check** (Preserved): The first-page header text was changed; Different first page was turned off

*QuireKit Classic display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C06/p01.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C06/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): The first-page header can be edited directly; “Different first page” is only in the “Page number → More settings” dialog, and clearing it also inserts a page number into this section, which then has to be deleted manually, a detour

**Export check** (Preserved): The first-page header text was changed; Different first page was turned off

*WPS Office (web) display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C06/p01.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C06/p02.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: First-page and non-first-page headers are correct

**Editing** (UI verdict: Editable): Click the first-page header and append text; Format → Page Style → Header: unticking Same content on first page turns off different first page, and the first page shows the ordinary header

**Export check** (Partial): The first-page header text was not changed; Different first page was turned off (after turning off Different first page, the first-page header is the same as the ordinary header, and the change was not kept)

*LibreOffice display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p01.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The first page shows “首页页眉” with an empty footer, and page 2 shows “非首页页眉”; the as-opened export is byte-identical to the original file; in the edited export “【已编辑】” appears only at the end of the first paragraph heading, and other parts are unchanged

**Editing** (UI verdict: Damaged): Double-click the header, type text at the end of the line, and clear "Different First Page" under Header and Footer: the first page then shows the non-first-page header, correct on screen. After that, saving the document fails (sectionStoryGraph is not a valid closed section story graph) and it cannot be exported. Export works normally when only the header text is edited.

**Export check** (Undecidable): There is no edit/export-ops.docx

*MROffice display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C06/p01.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C06/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: First-page and non-first-page headers are correct

**Editing** (UI verdict: Editable): Double-click the header and edit the first-page header text; then Layout → Margins → Custom Margins → Header and Footer, clear "Different First Page": the first page then shows the non-first-page header.

**Export check** (Preserved): The first-page header text was changed; Different first page was turned off

*WordCraft display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p01.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The first page shows “首页页眉” with an empty footer, and page 2 shows “非首页页眉”; but the page break falls in the middle of a paragraph, the character “第” stays at the end of page 1, and the body of page 2 starts from “2 页：…” (headers and footers are dimmed); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Double-click the header to edit the first-page header ("（已改）" kept on export). Clearing "Different First Page" on the Header and Footer tab works on screen for the moment, but after saving, different first page is restored (export still has titlePg); turning off different first page was not saved.

**Export check** (Partial): The first-page header text was changed; Different first page is still on

*GenOffice display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C06/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: First-page and non-first-page headers are correct

*Euro-Office display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C06/p01.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C06/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: First-page and non-first-page headers are correct; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Entered the first-page header and added “（已修改）” at the end, then cleared “Different first page” on the Header & Footer tab, and the first page of this section now shows the non-first-page header

**Export check** (Preserved): The first-page header text was changed; Different first page was turned off

*ONLYOFFICE display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p01.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: First-page and non-first-page headers are correct; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Editable): Double-click the first-page header to edit and change the text: succeeded. After clearing "Different first page" via Options → Different first page on the header, the page 1 header shows "C06-01 非首页页眉".

**Export check** (Preserved): The first-page header text was changed; Different first page was turned off

*docx-editor display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p01.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: First-page and non-first-page headers are correct, but the footer on page 2 wrongly shows the next section’s “偶数页页脚 第 2 页” (empty in Word); in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Editable): set the run text of /header[17] to change the first-page header, then set /section[1] titlePage=false turns off different first page, and the first page now shows the non-first-page header

**Export check** (Preserved): The first-page header text was changed; Different first page was turned off

*OfficeCLI display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C06/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C06/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: First-page and non-first-page headers are correct (headers and footers are dimmed in editing state); in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Partial): Double-click the header to edit it; appending "（已改）" to the first-page header succeeds, but after clearing Different first page on the Header and Footer tab, the first-page header becomes blank instead of showing the default header.

**Export check** (Preserved): The first-page header text was changed; Different first page was turned off

*Univer display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C06/p01.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C06/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continuous paper shows the first section’s “first page header” at the top, but does not paginate, so the “non-first-page header” of page 2 has nowhere to show; preserved in the round trip; in the edited export “【已编辑】” appears only at the end of the first paragraph heading, and the rest matches the as-opened export

**Editing** (UI verdict: Partial): Double-click the header to enter the "Header: text editing only" state; text appended to the first-page header is kept in the exported header after clicking Done. There is no "Different First Page" switch, so different first page cannot be turned off.

**Export check** (Partial): The first-page header text was changed; Different first page is still on

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-01-after.webp)

[← C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md) · [C06-02 Different odd and even →](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
