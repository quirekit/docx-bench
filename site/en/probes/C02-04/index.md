# C02-04 Spacing before and after

> HTML: https://quirekit.github.io/docx-bench/en/probes/C02-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md

C02 Paragraph · Common

- **Display check**: Spacing in points and in lines, merging of spacing after with the next paragraph's spacing before
- **Edit operation**: Change spacing before of 1 line to 12 pt and change spacing after
- **Test file**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C02-04.webp)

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
| [OfficeCLI](#officecli) | Wrong | Partial | Preserved | Preserved |
| [Univer](#univer) | Deviation | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Paragraph spacing and collapsing are correct; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C02/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Format Settings → Paragraph → Spacing: change the spacing before unit to pt and enter 12, and change spacing after to 1 line

**Export check** (Preserved): Spacing before before=240 beforeLines=0 (240 expected, no line unit); spacing after after=0 afterLines=100 (original 156/50)

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C02/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Editable): In the paragraph panel, change the spacing before unit to pt and enter 12, and change spacing after to 1 line; the export has before=240, afterLines=100

**Export check** (Preserved): Spacing before before=240 beforeLines=None (240 expected, no line unit); spacing after after=313 afterLines=100 (original 156/50)

*WPS Office (web) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C02/p04.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): Format → Paragraph → Spacing: after entering 12 pt and 6 pt, the dialog converts them to lines (0.77/0.38 lines); exported as before=240, after=119, values correct

**Export check** (Preserved): Spacing before before=240 beforeLines=None (240 expected, no line unit); spacing after after=119 afterLines=None (original 156/50)

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p04.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Paragraph dialog changes spacing before to 12 pt and spacing after to 18 pt, and the export has before 240, after 360; the dialog offers only the pt unit, and "1 line" is shown as 16 pt

**Export check** (Preserved): Spacing before before=240 beforeLines=None (240 expected, no line unit); spacing after after=360 afterLines=None (original 156/50)

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C02/p04.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): Paragraph dialog: spacing before of 1 line (shown as 15.6 pt) changed to 12 pt and spacing after to 3 pt; the layout changes accordingly; spacing can only be entered in pt

**Export check** (Preserved): Spacing before before=240 beforeLines=None (240 expected, no line unit); spacing after after=60 afterLines=None (original 156/50)

*WordCraft display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p04.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Paragraph spacing and collapsing of spacing after/before are correct; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Format → Paragraph: spacing before changed from 1 line (shown as 16 pt) to 12 pt and spacing after to 18 pt, both take effect; the dialog offers only the pt unit and cannot set by "lines"

**Export check** (Preserved): Spacing before before=240 beforeLines=None (240 expected, no line unit); spacing after after=360 afterLines=None (original 156/50)

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C02/p04.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Paragraph spacing and collapsing are correct; spacing before/after in line units and row heights are smaller than Word's (document grid)

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C02/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Paragraph spacing and collapsing are correct; row height is smaller than Word's; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Right-click → Paragraph Advanced Settings → Indents and Spacing: change spacing before 1 line to 12 pt and spacing after 0.5 line to 18 pt; spacing can only be entered as a length, with no "line" unit.

**Export check** (Preserved): Spacing before before=240 beforeLines=None (240 expected, no line unit); spacing after after=360 afterLines=None (original 156/50)

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p04.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): In the paragraph dialog, change the "1 line before" paragraph to 12 pt before and 18 pt after; spacing can only be set in points, and the original "line" unit is shown as 15.6/7.8 pt (read back 12/18).

**Export check** (Preserved): Spacing before before=240 beforeLines=None (240 expected, no line unit); spacing after after=360 afterLines=None (original 156/50)

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The 24 pt spacing after the previous paragraph and the 12 pt spacing before the next paragraph are not merged but added (spacing about 52 pt, Word about 39 pt); the paragraph spacing with 12 pt after is also too large

**Editing** (UI verdict: Partial): set paragraph spaceBefore=12pt, spaceAfter=10pt is overridden by the existing line-based values and has no effect; there is no command to clear beforeLines/afterLines, so the only way is set spaceBeforeLines/spaceAfterLines=0, after which the product's own preview lays out with spacing before and after at 0

**Export check** (Preserved): Spacing before before=240 beforeLines=0 (240 expected, no line unit); spacing after after=200 afterLines=0 (original 156/50)

*OfficeCLI display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C02/p04.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Paragraph spacing in points and its merging are correct; spacing in lines, 1 line before and 0.5 line after, is about 3 to 4 pt smaller than in Word

**Editing** (UI verdict: Editable): Right-click Paragraph Settings and change spacing before to 16px and after to 12px; export is 240/180 twips. The original "1 line before" (in line units) is shown as 0 in the panel.

**Export check** (Preserved): Spacing before before=240 beforeLines=0 (240 expected, no line unit); spacing after after=180 afterLines=0 (original 156/50)

*Univer display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C02/p04.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Spacing before and after in points and in lines is correct, but “Don’t add space between paragraphs of the same style” has no effect, and three paragraphs of the same style are still 12 pt apart; the setting is lost after the round trip

**Editing** (UI verdict: Partial): "Home → Spacing before/after → Custom" changes spacing before to 12 pt and after to 6 pt, and the editor shows it correctly; but the export writes both spacing before and after as 0

**Export check** (Partial): Spacing before before=0 beforeLines=None (240 expected, no line unit); spacing after after=0 afterLines=None (original 156/50)

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-04-after.webp)

[← C02-03 Line spacing](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md) · [C02-05 Tab stops →](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
