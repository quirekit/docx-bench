# C02-09 Asian typography

> HTML: https://quirekit.github.io/docx-bench/en/probes/C02-09/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-09/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md

C02 Paragraph · Common

- **Display check**: Punctuation compression, line-breaking rules (kinsoku), auto space between Asian and Latin text
- **Edit operation**: Toggle punctuation compression and auto space between Asian and Latin text.
- **Test file**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C02-09.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [MROffice](#mroffice) | Deviation | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | Partial | Partial | — |
| [WordCraft](#wordcraft) | Wrong | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Partial | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Unavailable | Partial | Partial |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Unavailable | Partial | Partial |
| [JitWord](#jitword) | Wrong | Unavailable | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C02/p13.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Consecutive punctuation is compressed to half width, and line width matches Word; line-breaking rules (kinsoku), the punctuation overflow switch and auto space between Asian and Latin text are all correct

**Editing** (UI verdict: Partial): Format Settings → Paragraph → Asian typography can turn off auto space between Asian and Latin text and between Chinese and digits; the document-level "punctuation compression" (compress punctuation marks only) has no entry in the interface

**Export check** (Partial): Punctuation compression unchanged (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 2 places (off→on, counted only when the attribute is written explicitly)

*QuireKit Classic display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C02/p13.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Punctuation compression, line-breaking rules (kinsoku) and spacing between Asian and Latin text all match Word; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): In the paragraph panel, tick "Allow line-start punctuation compression" and untick "Automatically adjust spacing between Chinese and Western text"; the exported topLinePunct and autoSpaceDE=0; there is no entry for the document-level "compress punctuation only" setting

**Export check** (Preserved): Punctuation compression changed (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 1); auto space between Asian and Latin text toggled in 1 place (off→on, counted only when the attribute is written explicitly)

*WPS Office (web) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C02/p13.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-09-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Punctuation compression, line-breaking rules (kinsoku) and auto space between Asian and Latin text are correct; the two paragraphs with "Allow punctuation to overflow the margin" off and "Control first and last characters per Chinese convention" off are still laid out by default, with the full stop left at the end of the first line

**Editing** (UI verdict: Editable): On the "Asian Typography" page of the paragraph dialog, tick allow line-start punctuation compression and untick auto adjustment of spacing between Chinese and Western text/numbers; the exported topLinePunct and autoSpaceDE/DN are 0; the ribbon "Asian Typography" button is grayed out, and there is no document-level "compress punctuation only" setting

**Export check** (Preserved): Punctuation compression changed (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 1); auto space between Asian and Latin text toggled in 2 places (off→on, counted only when the attribute is written explicitly)

*MROffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C02/p13.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-09-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Punctuation compression does not take effect; the two paragraphs with "Allow punctuation to overflow the margin" off and "Control first and last characters per Chinese convention" off are still laid out by default; the paragraph with auto adjustment off still gets spaces; after the round trip these three paragraph settings are lost

**Editing** (UI verdict: Partial): Format → Paragraph → Asian Typography can adjust punctuation spacing; the document-level "compress punctuation only" is in Tools → Options → Asian Layout, which is a document setting but is reached through Options; the exported settings.xml has no characterSpacingControl, so the document-level punctuation compression is lost

**Export check** (Partial): Punctuation compression unchanged (characterSpacingControl compressPunctuation→None, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 1 place (off→on, counted only when the attribute is written explicitly) (2 more places went off→on but the attribute was omitted, possibly because the export dropped the attribute, so not counted)

*LibreOffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p13.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p13.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-09-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Punctuation compression does not take effect (consecutive punctuation is not compressed to half width), and in the default paragraph the full stop does not hang outside the line end but carries the previous character to the next line; the paragraphs with overflow off, first/last control off and auto space between Asian and Latin text are correct; round trip: Word opens it with the same display, but the export changes characterSpacingControl from compressPunctuation to doNotCompress

**Editing** (UI verdict: Editable): On the "Asian Typography" page of the paragraph dialog, tick compress line-start punctuation and untick adding space between Asian text and Western text; the exported topLinePunct and autoSpaceDE=0; there is no entry for the document-level "compress punctuation only" setting

**Export check** (Preserved): Punctuation compression changed (characterSpacingControl compressPunctuation→doNotCompress, paragraph topLinePunct added 1); auto space between Asian and Latin text toggled in 1 place (off→on, counted only when the attribute is written explicitly)

*WordCraft display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p13.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-09-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line-breaking rules (kinsoku), moving an opening bracket to the next line and auto space between Asian and Latin text are correct; consecutive punctuation is not compressed to half width; allowing punctuation to overflow the margin does not take effect, and the full stop does not hang but wraps to the next line with two characters; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Format → Paragraph → Asian Typography: after ticking "Automatically adjust spacing between Chinese and Western text/numbers" for the paragraph with auto space off, spacing appears between Asian and Latin text; "Allow line-start punctuation compression" can be toggled, and no separate entry was found for the document-level "compress punctuation only"

**Export check** (Preserved): Punctuation compression changed (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 1); auto space between Asian and Latin text toggled in 2 places (off→on, counted only when the attribute is written explicitly)

*GenOffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C02/p13.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-09-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Punctuation compression does not take effect; the full stop does not hang outside the line end; no space is added automatically between Asian and Latin text or between Chinese and digits; round trip: the document-level punctuation compression setting is lost; the paragraph-level settings that turn off line-start/line-end kinsoku, punctuation overflow and auto space between Asian and Latin text are lost, and the layout follows the defaults (on)

*Euro-Office display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C02/p13.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C02/reopen/export/p13.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Unavailable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Punctuation compression does not take effect; the full stop does not hang outside the line end; no space is added automatically between Asian and Latin text or between Chinese and digits; round trip: the paragraph settings turning off kinsoku, punctuation overflow and auto space between Asian and Latin text are lost

**Editing** (UI verdict: Unavailable): Consecutive punctuation is not compressed and no automatic space is added between Asian and Latin text, so the feature itself is not displayed; neither the paragraph advanced settings, the Layout tab nor File → Advanced settings has switches for punctuation compression or auto space between Asian and Latin text

**Export check** (Partial): Punctuation compression changed (characterSpacingControl compressPunctuation→doNotCompress, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 0 places (off→on, counted only when the attribute is written explicitly) (2 more places went off→on but the attribute was omitted, possibly because the export dropped the attribute, so not counted)

*ONLYOFFICE display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p13.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p13.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p13.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-09-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): There is no Asian typography setting entry (neither punctuation compression nor auto space between Asian and Latin text has a switch); typing next to it is possible

**Export check** (Not reflected): Punctuation compression unchanged (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 0 places (off→on, counted only when the attribute is written explicitly)

*docx-editor display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p13.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Punctuation compression is extended to all punctuation; the full stop does not hang outside the line end; the full stop in the kinsoku-off paragraph does not land at the start of a line; no space is added automatically between Asian and Latin text or between Chinese and digits

**Editing** (UI verdict: Editable): set / charSpacingControl=doNotCompress turns off punctuation compression, and set paragraph autoSpaceDE/autoSpaceDN=false turns off the automatic spacing between Asian text and Latin text and numbers

**Export check** (Preserved): Punctuation compression changed (characterSpacingControl compressPunctuation→doNotCompress, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 2 places (off→on, counted only when the attribute is written explicitly)

*OfficeCLI display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C02/p13.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-09-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Unavailable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Punctuation compression and full-stop hanging are correct; the paragraphs with punctuation overflow off and kinsoku off are still laid out by default, with the opening bracket left at the end of the line, and the paragraph with auto adjustment off still gets spaces; after the round trip the three settings of punctuation compression, kinsoku off and auto space off are lost

**Editing** (UI verdict: Unavailable): A paragraph with pagination switches such as widow/orphan control and keep with next turned off is displayed the same as the default paragraph, and Paragraph Settings, right-click and the menus have no pagination control entry

**Export check** (Not reflected): Punctuation compression unchanged (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 0 places (off→on, counted only when the attribute is written explicitly) (2 more places went off→on but the attribute was omitted, possibly because the export dropped the attribute, so not counted)

*Univer display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C02/p13.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p13.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p13.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-09-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Unavailable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Punctuation compression does not take effect (consecutive punctuation at full width), the full stop does not hang at the line end, the kinsoku-off paragraph still applies kinsoku, and no space is added automatically between Asian and Latin text or between Chinese and digits; only basic line-start/line-end kinsoku is correct; after the round trip the overflow, kinsoku and auto-space settings of each paragraph are lost

**Editing** (UI verdict: Unavailable): The ribbon, the paragraph panel and right-click have no switch for punctuation compression or automatic spacing between Asian and Latin text; after import punctuation is not compressed and no spacing is added between Asian and Latin text, so the feature itself is not shown

**Export check** (Not reflected): Punctuation compression unchanged (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 0 places (off→on, counted only when the attribute is written explicitly) (2 more places went off→on but the attribute was omitted, possibly because the export dropped the attribute, so not counted)

*JitWord display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p07.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p07.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-09-after.webp)

[← C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) · [C02-10 Outline level →](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
