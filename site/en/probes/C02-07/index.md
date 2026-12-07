# C02-07 Pagination control

> HTML: https://quirekit.github.io/docx-bench/en/probes/C02-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md

C02 Paragraph · Common

- **Display check**: Widow/orphan control, keep with next, keep lines together, page break before
- **Edit operation**: Toggle "Keep with next" and "Keep lines together", and add page break before to a paragraph.
- **Test file**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C02-07.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Partial | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Pending review | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C02/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C02/p08.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C02/p09.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C02/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page break before, widow/orphan control, keep with next and keep lines together all match Word

**Editing** (UI verdict: Editable): Format Settings → Paragraph → Pagination: turn off "Keep with next", turn on "Keep lines together", and tick "Page break before" for a paragraph; the pagination changes accordingly

**Export check** (Preserved): Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 1 place

*QuireKit Classic display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C02/p07.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C02/p08.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C02/p09.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C02/p10.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-07-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Editable): In the paragraph panel on the right, clear "Keep with next" and check "Keep lines together" and "Page break before"; export has keepLines and pageBreakBefore in effect.

**Export check** (Partial): Keep with next toggled in 0 places, keep lines together toggled in 1 place, page break before added in 1 place

*WPS Office (web) display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C02/p07.webp)
- ![WPS Office (web) p08](https://quirekit.github.io/docx-bench/img/kdocs/C02/p08.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C02/p09.webp)
- ![WPS Office (web) p10](https://quirekit.github.io/docx-bench/img/kdocs/C02/p10.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-07-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: After the round trip, extra gaps appear between Asian and Latin text; pagination is unchanged.

**Editing** (UI verdict: Editable): Format → Paragraph → Text Flow: Keep with next paragraph checked, Allow to split unchecked (keep lines together), and Insert page break before; pagination changes immediately in the UI

**Export check** (Partial): Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 0 places

*LibreOffice display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p07.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p08.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p09.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p10.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-07-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page break before, widow/orphan control, keep with next and keep lines together all match Word; the line before a soft return is not justified-stretched as in Word

**Editing** (UI verdict: Editable): In the paragraph dialog "Line and Page Breaks", untick keep with next and keep lines together, and tick page break before for "填充行 10"; in the export keepNext and keepLines are removed and pageBreakBefore is written

**Export check** (Preserved): Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 1 place

*MROffice display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C02/p07.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C02/p08.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C02/p09.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C02/p10.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-07-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Page break before, widow/orphan control, keep with next and keep lines together are all correct; when justified, the extra space is concentrated at the spaces around digits

**Editing** (UI verdict: Editable): Paragraph dialog → Line and Page Breaks: tick keep with next, keep lines together and page break before for the note paragraph, and the paragraph moves to the next page

**Export check** (Preserved): Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 1 place

*WordCraft display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p08.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p09.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p10.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-07-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page break before, widow/orphan control, keep with next and keep lines together all match Word; Word stretches justified lines ending in a line break to full width, but GenOffice does not; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Right-click → Paragraph… → Line and Page Breaks: clear "Keep with next" and "Keep lines together" and check "Page break before" for "填充行 20"; the layout reflows accordingly, and export is keepNext/keepLines val=0 and pageBreakBefore.

**Export check** (Preserved): Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 1 place

*GenOffice display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C02/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C02/p08.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C02/p09.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C02/p10.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-07-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Pagination control matches Word; when justified, the extra white space is concentrated at the spaces on both sides of the numbers, which differs from Word's character-by-character distribution

*Euro-Office display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C02/p07.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C02/p08.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C02/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C02/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Pagination control is correct; when the probe paragraph is justified, the extra white space is concentrated at the spaces on both sides of the numbers, which differs from Word's character-by-character distribution; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Right-click → Paragraph Advanced Settings → Line and Page Breaks: clear "Keep with next" on one paragraph and "Keep lines together" on another, and check Page break before for "填充行 10"; pagination reflows accordingly.

**Export check** (Preserved): Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 1 place

*ONLYOFFICE display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p07.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p08.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p10.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-07-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page break before, widow/orphan control, keep with next and keep lines together all match Word

**Editing** (UI verdict: Editable): In the paragraph dialog "Pagination", turn off "Keep with next" (originally true) and turn off "Keep lines together" (originally true; the paragraph then splits across pages 10/11), and check "Page break before" for "填充行 10" (read back true).

**Export check** (Preserved): Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 1 place

*docx-editor display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p07.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p08.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p09.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p10.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Pending review · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page break before takes effect; the preview line height is slightly larger and shifts the pagination backward as a whole, and the three paragraphs for widow/orphan control, keep with next and keep lines together do not fall on a page boundary, so they cannot be checked from the page

**Editing** (UI verdict: Editable): set paragraph keepNext=false turns off "keep with next", keepLines=false turns off "keep lines together" (=true turns them back on), and pageBreakBefore=true adds a page break before to "填充行 05"

**Export check** (Preserved): Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 1 place

*OfficeCLI display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C02/p07.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C02/p08.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C02/p09.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C02/p10.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-07-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Page break before, widow/orphan control, keep with next and keep lines together all match Word

**Editing** (UI verdict: Preserved only): The pagination control properties can be kept, but paragraph settings have no switches for keep with next, keep lines together or page break before; Insert → Breaks has no page break either

**Export check** (Not reflected): Keep with next toggled in 0 places, keep lines together toggled in 0 places, page break before added in 0 places

*Univer display (p07-p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C02/p07.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C02/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C02/p09.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C02/p10.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-07-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The Word view does not paginate, so page break before, widow/orphan control, keep with next and keep lines together cannot be shown; the export loses page break before, keep with next and keep lines together, and the "keep lines together" paragraph is written as justified, so its lines are stretched apart in Word

**Editing** (UI verdict: Unavailable): Continuous view does not paginate, so page break before, widow/orphan control, keep with next and keep lines together cannot be shown; the paragraph indent and line spacing panels do not have these switches either

**Export check** (Partial): Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 0 places

*JitWord display (p03-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C02/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C02/p05.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p03.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-07-after.webp)

[← C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) · [C02-08 Drop cap and in margin →](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
