# C06-07 Header border line and distance from the edge

> HTML: https://quirekit.github.io/docx-bench/en/probes/C06-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md

C06 Headers, footers and page numbers · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the header border line and the header-to-boundary distance
- **Test file**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C06-07.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Partial | Partial | Partial |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Unavailable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Border and distance from the edge match (position shifted down by about 4 pt); round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C06/p14.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Header and footer distance from the edge is correct, and the header dark blue double-line bottom border is correct (the header area is dimmed per editing-interface convention)

**Editing** (UI verdict: Partial): The header toolbar “From top” can change the distance, but opening “Borders and Shading” or right-clicking leaves header editing, so the header border line cannot be changed.

**Export check** (Partial): Header border unchanged ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]); header distance from edge 567→1134

*QuireKit Classic display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C06/p14.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; headers and footers are faded by convention in the editing view, and the positions of double-line and single-line borders are correct; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): The header rule was changed from a double line to a dashed line and the header margin in Page Setup from 1 to 2 cm; the export has bottom=dashed and header=1134

**Export check** (Preserved): Header border changed ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'dashed', '4', '1f3864'), ('bottom', 'double', '6', '1f3864')]); header distance from edge 567→1134

*WPS Office (web) display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C06/p14.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-07-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The header double-line bottom border, footer single-line top border and distance from the edge match

**Editing** (UI verdict: Editable): Format → Page Style → Page: top margin (header to boundary) changed from 1 cm to 1.5 cm; in the header paragraph, Format → Paragraph → Border changes the double bottom border to red

**Export check** (Preserved): Header border changed ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864'), ('bottom', 'double', '6', 'ff4000')]); header distance from edge 567→850

*LibreOffice display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p14.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-07-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The header dark blue double-line bottom border, footer single-line top border and 1 cm distance from the edge match (the double line is drawn as two thin lines)

**Editing** (UI verdict: Editable): On the Header & Footer tab, “Header from Top” was changed to 2 cm, and Home → Borders/Shading → Style changed the header bottom border of the edited page to a 1.5 pt single line; run on its own, the export is header 1134 and that page’s header has pBdr bottom single sz 12

**Export check** (Undecidable): There is no edit/export-ops.docx

*MROffice display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C06/p14.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-07-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The header double-line bottom border, footer single-line top border and distance from the edge match (the double line is slightly thinner)

**Editing** (UI verdict: Partial): In the header, Home → Borders → Borders and Shading changed the bottom border from a double line to a thick line; Page Setup has no header/footer distance from edge, so the distance cannot be changed

**Export check** (Partial): Header border changed ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864'), ('bottom', 'thick', '6', '1f3864')]); header distance from edge 567→567

*WordCraft display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p14.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-07-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The 1 cm header and dark blue double-line bottom border are positioned correctly (the double line is shown as two thin faint lines); the footer is about 2 cm from the bottom edge of the page, clearly higher than Word’s 1 cm; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Header & Footer → Header from Top changed from 1 cm to 2 cm, taking effect and exporting header=1134; the header border can only be set by position through the Home → Paragraph Borders drop-down (after changing to the top border the original double bottom border is replaced), and in the header the Format → Borders and Shading… dialog is disabled as a whole, so line style and color cannot be changed

**Export check** (Preserved): Header border changed ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864'), ('top', 'single', '4', 'auto')]); header distance from edge 567→1134

*GenOffice display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Header and footer distance from the edge and the footer single line are correct, but the header dark blue double-line bottom border is shown as a single thin line

*Euro-Office display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C06/p14.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Header and footer distance from the edge is correct, but the header double-line bottom border is shown as a single thin line; round trip: the header double-line bottom border becomes a single line

**Editing** (UI verdict: Partial): Double-click the header, Header and Footer → change Header from Top from 28.35 to 45 pt, and the header moves down; right-click the header paragraph → Paragraph Advanced Settings → Borders and Shading, change the bottom border to 1.5 pt red. Borders offer only weight and color, with no line styles such as double; the original double bottom border is shown as a single line.

**Export check** (Preserved): Header border changed ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'single', '12', 'ff0000'), ('bottom', 'single', '6', '1f3864')]); header distance from edge 567→900

*ONLYOFFICE display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p14.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export/p14.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export-edited/p14.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-07-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The header double-line bottom border, footer single-line top border and distance from the edge match

**Editing** (UI verdict: Partial): In the header, “Options → Header distance from edge” can change the header distance from the edge from 0.39 to 0.6 inch; there is no entry for the header paragraph border line (neither the paragraph dialog nor the format menu has border settings)

**Export check** (Partial): Header border unchanged ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]); header distance from edge 567→864

*docx-editor display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p14.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The header double-line bottom border, footer single-line top border and distance from the edge match; an extra blank page p19 appears before the section

**Editing** (UI verdict: Editable): set header paragraph pbdr.bottom=single;12;C00000 changes the dark blue double bottom border to a red single line, and set /section[9] marginHeader=1.5cm changes the header-to-boundary distance

**Export check** (Preserved): Header border changed ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864'), ('bottom', 'single', '12', 'c00000')]); header distance from edge 567→850

*OfficeCLI display (p19-p20)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![OfficeCLI p19](https://quirekit.github.io/docx-bench/img/officecli/C06/p19.webp)
- ![OfficeCLI p20](https://quirekit.github.io/docx-bench/img/officecli/C06/p20.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-07-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The header double-line bottom border, footer single-line top border and distance from the edge match

**Editing** (UI verdict: Partial): On the Header & Footer tab, Header top margin 37.8 changed to 50, and the export has header=750; neither the Header & Footer tab nor the paragraph settings offers a border, so the bottom border line of the header cannot be changed

**Export check** (Partial): Header border unchanged ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]); header distance from edge 567→750

*Univer display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C06/p14.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-07-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: At the bottom of the page the last section’s footer and its single-line top border are shown, nearly 1 cm from the edge; but this section’s header and its dark blue double-line bottom border are not displayed (the top of the page shows the first section’s header); preserved in the round trip

**Editing** (UI verdict: Unavailable): The header of this section and its double bottom border are not displayed; double-clicking the footer only enters a "text editing only" state, and there is no setting for header/footer border lines or distance from the edge

**Export check** (Not reflected): Header border unchanged ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]); header distance from edge 567→567

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C06/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-07-after.webp)

[← C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) · [C07-01 Horizontal and vertical merging →](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
