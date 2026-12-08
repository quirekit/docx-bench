# C11-04 Footnote separator and continuation separator

> HTML: https://quirekit.github.io/docx-bench/en/probes/C11-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C11-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md

C11 Footnotes and endnotes · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the footnote text and confirm the separator is unchanged
- **Test file**: [documents/probes/docx/C11-脚注与尾注.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C11-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | — | Partial | Partial |
| [MROffice](#mroffice) | Wrong | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | — | Partial | — |
| [WordCraft](#wordcraft) | Deviation | — | Preserved | — |
| [GenOffice](#genoffice) | Deviation | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | — | Preserved | Preserved |
| [Univer](#univer) | Correct | — | Preserved | Preserved |
| [JitWord](#jitword) | Missing | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continuation takes effect, but the continuation separator does not follow the text-area width, and the continuation page body is empty; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p07-p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C11/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C11/p08.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C11/p09.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Short separator correct, footnote 4 continues across pages with the “(continued on next page)” notice, and the continuation separator matches Word

**Editing** (UI verdict: Editable): After clicking the footnote reference, "Edit note" enters the footnote body, and typing new text takes effect.

*QuireKit Classic display (p07-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C11/p07.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C11/p08.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Short separator and the continuation of footnote 4 across pages are correct, but the “(continued on next page)” continuation notice is missing; round trip: the “(continued on next page)” continuation notice is lost

*WPS Office (web) display (p06-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C11/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C11/p07.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p07.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p07.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Footnote 4 continues across pages, but the last body line “较长脚注的引用⁴，其后强制分页” is covered by the footnote area and only its upper half shows; the “(continued on next page)” notice is missing, and the continuation separator is a full-width long line (a short line in Word)

*MROffice display (p07-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C11/p07.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C11/p08.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The separator and continuation are correct, missing "（转下页）", and the numbering is circled ⑦–⑩; after the round trip the numbering is wrong in the same way and the notice is lost

*LibreOffice display (p07-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p07.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p08.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p07.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Short separator, continuation and “(continued on next page)” correct, but the numbering is shown as circled ①–④ (should be Arabic superscript numerals), and the continuation separator spans the full width (a short line in Word)

*WordCraft display (p07-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p08.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The short separator on the first page is correct; the last line containing the reference to footnote 4 is pushed to the next page, and footnote 4 is placed whole on p08, not continued, and the continuation separator and the “(continued on next page)” notice do not appear. The left side of the p07 and p08 interface screenshots is cropped, so they were checked against the exported pages; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p07-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C11/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C11/p08.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Short separator correct, but footnote 4 fits whole on this page and is not continued, and the continuation separator and the “(continued on next page)” notice do not appear; round trip: the punctuation compression setting (compressPunctuation) is lost, and line break positions in the long paragraph change slightly (not a downgrade)

*Euro-Office display (p09-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C11/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C11/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Short separator correct, footnote 4 fits whole on this page and is not continued, and the continuation separator and notice do not appear; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p09-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p10.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): Typing "（改）" in the continued footnote succeeds; but the three short footnotes and the beginning of the long footnote on this page are not shown, only the continued paragraph on the next page is editable, and the short separator on the first page cannot be checked.

*docx-editor display (p07-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p07.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p08.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Footnotes are stacked repeatedly in the preview, the long footnote 4 is not continued, and there is no continuation separator or “(continued on next page)”

*OfficeCLI display (p26-p46)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![OfficeCLI p26](https://quirekit.github.io/docx-bench/img/officecli/C11/p26.webp)
- ![OfficeCLI p27](https://quirekit.github.io/docx-bench/img/officecli/C11/p27.webp)
- ![OfficeCLI p28](https://quirekit.github.io/docx-bench/img/officecli/C11/p28.webp)
- ![OfficeCLI p29](https://quirekit.github.io/docx-bench/img/officecli/C11/p29.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The four footnotes, short separator, continuation and "(continued on next page)" are all correct; the continuation page is on the same page as the body text of the next probe (pagination differs).

*Univer display (p06-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C11/p06.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C11/p07.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The four footnotes, short separator and continuation separator are not shown; all footnotes are lost in export.

*JitWord display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C11/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p03.webp)

[← C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) · [C12-01 Insertion and deletion tracked changes →](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
