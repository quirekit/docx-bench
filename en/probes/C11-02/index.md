# C11-02 Long footnote continued across pages

> HTML: https://quirekit.github.io/docx-bench/en/probes/C11-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C11-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md

C11 Footnotes and endnotes · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the text of a long footnote that spans pages
- **Test file**: [documents/probes/docx/C11-脚注与尾注.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C11-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Partial | Partial |
| [LibreOffice](#libreoffice) | Deviation | Editable | Partial | — |
| [MROffice](#mroffice) | Wrong | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Partial | Preserved | Preserved |
| [Univer](#univer) | Correct | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continuation across pages takes effect, but the footnote area on the continuation page still has a short separator and the “(continued on next page)” notice is missing; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C11/p03.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C11/p04.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C11/p05.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C11/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The new section starts on a new page, the long footnote continues across pages with a "（转下页）" continuation notice, and the continuation separator matches Word; footnote 2 of this section is positioned correctly

**Editing** (UI verdict: Editable): After clicking the long footnote reference, "Insert → Note → Edit note" enters the footnote body, and after changing the text the footnote continues across pages normally.

**Export check** (Preserved): Long footnote 763→768 characters, similarity 1.00

*QuireKit Classic display (p03-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C11/p03.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C11/p04.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C11/p05.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Footnote continuation across pages takes effect, but the “(continued on next page)” continuation notice is missing; round trip: the “(continued on next page)” continuation notice is lost, and footnotes has no continuationNotice

**Editing** (UI verdict: Editable): Directly type "【脚注已改】" at the start of the long footnote at the bottom of the page; the change takes effect in the exported footnotes and the rest of the content is kept.

**Export check** (Preserved): Long footnote 763→769 characters, similarity 1.00

*WPS Office (web) display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C11/p03.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C11/p04.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p03.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p03.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Continuation across pages takes effect, but the “(continued on next page)” is missing; the numbers are circled numerals and continue from the previous section (⑥⑦) instead of Arabic numerals restarting each section; after the round trip the numbering is wrong in the same way and the notice is lost

**Editing** (UI verdict: Editable): Clicking directly into the long footnote at the bottom of the page and typing "（已改）" at the start, the footnote still continues to the next page after reflowing

**Export check** (Preserved): Long footnote 763→767 characters, similarity 1.00

*LibreOffice display (p03-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p03.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p04.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p05.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p03.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Footnote continuation across pages takes effect, but the last body line “长脚注的引用位于本段¹，其后强制分页” is covered by the footnote area and only its upper half shows; the “(continued on next page)” is missing, and the continuation separator is a full-width long line (a short line in Word)

**Editing** (UI verdict: Editable): Click the text of the long footnote that spans pages in the footnote area at the bottom of the page to edit it directly; in the exported footnotes.xml this footnote reads "这是一条很长的（已改）脚注…".

**Export check** (Preserved): Long footnote 763→767 characters, similarity 1.00

*MROffice display (p03-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C11/p03.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C11/p04.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C11/p05.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Continuation across pages and “(continued on next page)” are correct, but the numbers are shown as circled ①② (should be Arabic numerals 1, 2) and are not superscript, and the continuation separator spans the full width (a short line in Word)

**Editing** (UI verdict: Editable): Click directly into the long footnote at the bottom of the page and insert LFN; the footnote still continues across pages and keeps the "continued on next page" notice.

**Export check** (Preserved): Long footnote 763→766 characters, similarity 1.00

*WordCraft display (p03-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p03.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p04.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p05.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The last line, which contains the long footnote reference, is pushed to the next page, and the whole long footnote is placed on p04, with no continuation across pages, no "(continued on next page)" notice and no continuation separator; footnote 2 of this section on p05 is correct. The p04 screenshot is cropped on the left, so it was checked against the exported page. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Partial): Double-click the long footnote that spans pages to open a plain-text "Edit Footnote" box; add "【已改】" at the start and confirm. footnotes.xml is written on export and the three-part structure is kept, but the footnote does not refresh on screen; the file must be reopened to show the new text. Footnotes can only be edited as plain text, not formatted.

**Export check** (Preserved): Long footnote 763→767 characters, similarity 1.00

*GenOffice display (p03-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C11/p04.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C11/p05.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Continuation across pages takes effect, but the “(continued on next page)” notice is missing, the continuation separator spans the full width, and an extra blank page (p03) appears before this probe; round trip: the punctuation compression setting (compressPunctuation) is lost, and line break positions in the long paragraph change slightly (not a downgrade)

*Euro-Office display (p04-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C11/p04.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C11/p05.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C11/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continuation across pages takes effect, but the “(continued on next page)” notice is missing, the continuation separator spans the full width (a short line in Word), and an extra blank page appears before this probe; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Clicking directly in the footnote area at the bottom of the page, text is added at the start of the long footnote and in the part that continues to the next page, and the footnote reflows accordingly

**Export check** (Preserved): Long footnote 763→776 characters, similarity 0.99

*ONLYOFFICE display (p03-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p03.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p04.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p06.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Click at the end of the continued part of the long footnote that spans pages and type "（改）": succeeded, and the footnote still continues on the next page.

**Export check** (Preserved): Long footnote 763→766 characters, similarity 1.00

*docx-editor display (p03-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p03.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p04.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p05.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The long footnote is not continued across pages and is repeated several times as a whole after the body text, with no continuation separator or “(continued on next page)”; the probe heading and the body are split over different pages with many blank pages in between

**Editing** (UI verdict: Editable): set /footnote[@footnoteId=7]/p[1]/r[3] text= changes the first paragraph of a long footnote, and the following two continued paragraphs are kept; setting the footnote text directly clears the last two paragraphs, so the run must be changed

**Export check** (Partial): Long footnote 763→388 characters, similarity 0.67; the footnote content is heavily rewritten or shortened (original text lost)

*OfficeCLI display (p03-p24)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C11/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C11/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C11/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C11/p06.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The long footnote continues across pages with “(continued on next page)”, and the next page shows the continuation first and then this page’s footnote 2; the second page’s body shares a page with the continuation (Word puts the continuation on a page of its own, so pagination differs)

**Editing** (UI verdict: Editable): Clicking the footnote area at the bottom of the page allows typing directly at the end of the continued long footnote, and both the display and the exported footnotes.xml take effect

**Export check** (Preserved): Long footnote 763→769 characters, similarity 1.00

*Univer display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C11/p03.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C11/p04.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The long footnote and its reference mark are not displayed, so continuation and “(continued on next page)” cannot be shown; all footnotes are lost in the export

**Editing** (UI verdict: Unavailable): The long footnote and its reference mark are both not displayed, and there is no footnote entry, so footnote text cannot be changed

**Export check** (Not reflected): This probe has no footnote reference in the export.

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C11/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-02-after.webp)

[← C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) · [C11-03 Endnote position →](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
