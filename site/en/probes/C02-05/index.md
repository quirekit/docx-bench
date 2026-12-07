# C02-05 Tab stops

> HTML: https://quirekit.github.io/docx-bench/en/probes/C02-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md

C02 Paragraph · Common

- **Display check**: Left, center, right, decimal alignment and leaders
- **Edit operation**: Add a decimal-aligned tab stop with a leader, and delete a tab stop
- **Test file**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C02-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Wrong | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Wrong | Editable | Preserved | — |
| [GenOffice](#genoffice) | Wrong | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Partial | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Preserved only | Partial | Partial |
| [JitWord](#jitword) | Wrong | Unavailable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Alignment is correct; dash leaders are drawn on the baseline and middle-dot leaders are drawn as periods. Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C02/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left/center/right and decimal-aligned tab stops are correct, and the four leaders (dot, dash, underscore, middle dot) are all shown; the blank space at both ends of the leaders is slightly larger than in Word.

**Editing** (UI verdict: Partial): Format Settings → Paragraph → Tab stops…: a tab stop with a dotted leader can be added and one deleted, but alignment has only start/center/end and no decimal alignment; the paragraph dialog does not allow editing a paragraph that already has a decimal tab stop

**Export check** (Partial): Added tab stops [('right', 6803, 'dot')]; deleted tab stops [('center', 4513, 'none')] (the added one is not a decimal tab stop with a leader)

*QuireKit Classic display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C02/p05.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Decimal alignment and the four leaders are correct. Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Editable): After View → Ruler, double-clicking a tab stop opened “Set Tab Stops”; a 30-character decimal-aligned tab stop with a dot leader was added and the original tab stop deleted; the export has decimal and leader=dot

**Export check** (Preserved): Added tab stops [('decimal', 6300, 'dot')]; deleted tab stops [('decimal', 4513, 'none')]

*WPS Office (web) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C02/p05.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): Format → Paragraph → Tabs: the 1.48 cm tab stop deleted, and a new 12 cm decimal tab stop added with a dotted leader

**Export check** (Preserved): Added tab stops [('decimal', 6803, 'dot')]; deleted tab stops [('left', 840, 'none')]

*LibreOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p05.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left, center, right and decimal alignment are correct; the dot, dash and middle-dot leaders are not shown, and the underscore leader is drawn low, below the line.

**Editing** (UI verdict: Editable): Paragraph → Tab stops dialog adds a 12 cm decimal-aligned tab stop with a dot leader and clears the original 7.96 cm tab stop; the exported tab is decimal 6803, leader dot, and the original 4513 is deleted

**Export check** (Preserved): Added tab stops [('decimal', 6803, 'dot')]; deleted tab stops [('decimal', 4513, 'none')]

*MROffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C02/p05.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Left, center and right tab stops and the four leaders are correct, but the decimal-aligned tab stop is laid out right-aligned, with the decimal points of the numbers not lined up.

**Editing** (UI verdict: Editable): Paragraph dialog → Tab stops: add a 12 cm decimal-aligned tab stop with a dotted leader and clear the 7.96 cm centered tab stop; the layout changes accordingly

**Export check** (Preserved): Added tab stops [('decimal', 6803, 'dot')]; deleted tab stops [('center', 4513, 'none')]

*WordCraft display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p05.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left/center/right tab stops and the four leaders (dot, dash, underscore, middle dot) are correct; the decimal-aligned tab stop is shown right-aligned, with the decimal points of the numbers not lined up. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Editable): Right-click → Paragraph… → Tabs…: add a 10 cm decimal tab stop with a dot leader to the "数量" paragraph, and select the original 7.96 cm tab stop and "Clear" it; both take effect, and export is decimal 5669 leader=dot (the decimal tab stop is still shown as right-aligned on screen, a display problem).

**Export check** (Preserved): Added tab stops [('decimal', 5669, 'dot')]; deleted tab stops [('decimal', 4513, 'none')]

*GenOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C02/p05.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The decimal tab stop does not take effect and the numbers sit right against the labels; left, center and right alignment and the leaders are correct.

*Euro-Office display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C02/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The decimal tab stop does not take effect and the numbers sit right against the labels. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts.

**Editing** (UI verdict: Partial): Right-click → Paragraph Advanced Settings → Tabs: add a 300 pt right-aligned tab stop with a dot leader and delete the original 225.638 pt tab stop; takes effect. Alignment offers only left, center and right, with no decimal alignment, and the original decimal tab stop cannot be set back either.

**Export check** (Partial): Added tab stops [('right', 6000, 'dot')]; deleted tab stops [('decimal', 4513, 'none')] (the added one is not a decimal tab stop with a leader)

*ONLYOFFICE display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p05.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): In the paragraph dialog "Tabs", add a 5.5-inch decimal-aligned tab stop with a dot leader and click Clear to delete one original tab stop (3 originally, 4 after adding, 3 after deleting).

**Export check** (Preserved): Added tab stops [('decimal', 7920, 'dot')]; deleted tab stops [('left', 840, 'none')]

*docx-editor display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p05.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Leaders are correct; the positions of the left-aligned and centered tab stops are shifted right, and the decimal tab stop does not take effect

**Editing** (UI verdict: Editable): remove /body/p/tab[1] deletes the original decimal tab stop, and add --type tab pos=6800 val=decimal leader=dot adds a decimal tab stop with a dotted leader

**Export check** (Preserved): Added tab stops [('decimal', 6800, 'dot')]; deleted tab stops [('decimal', 4513, 'none')]

*OfficeCLI display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C02/p05.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Preserved only · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Left/center/right alignment and the leaders are correct; the decimal-aligned tab stop does not take effect and the numbers are laid out left-aligned; after the round trip, decimal alignment becomes left alignment.

**Editing** (UI verdict: Preserved only): The tab stop layout can be kept, but paragraph settings have only alignment, indents, spacing and line spacing, with no tab stop entry, and the ruler is not shown either

**Export check** (Not reflected): Added tab stops none; deleted tab stops none

*Univer display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C02/p05.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p05.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: None of the custom tab stops take effect and the text follows default tab stops: centered, right-aligned and decimal-aligned positions are wrong, and none of the right-aligned leaders (dots, hyphens, underscores, middle dots) are shown; tab stops are preserved after the round trip

**Editing** (UI verdict: Unavailable): Custom tab stops do not take effect and leaders are not shown; there is no ruler, and neither the paragraph indent panel nor the right-click menu has a tab stop entry, so tab stops cannot be added or deleted

**Export check** (Not reflected): Added tab stops none; deleted tab stops none

*JitWord display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-05-after.webp)

[← C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md) · [C02-06 Paragraph borders and shading →](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
