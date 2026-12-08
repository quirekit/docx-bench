# C07-05 Diagonal header

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md

C07 Table · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the text of the diagonal header and delete the diagonal line
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Missing | Unavailable | Lost | — |
| [WordCraft](#wordcraft) | Missing | Unavailable | Lost | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Missing | — | Lost | — |
| [ONLYOFFICE](#onlyoffice) | Missing | Unavailable | Lost | Lost |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Missing | Unavailable | Lost | Lost |
| [JitWord](#jitword) | Missing | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Both the top-left diagonal line and the backslash diagonal line are shown. Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C07/p08.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Both the top-left diagonal line and the backslash diagonal line are shown.

**Editing** (UI verdict: Partial): The diagonal-header text can be edited, and "Select border position → Clear diagonal" can remove the diagonal line, but clicking the end of right-aligned text turns into a cell selection, and after the change the text is clipped by the cell's right edge.

**Export check** (Preserved): The text of the first cell was changed; the upper-left diagonal line was deleted and the upper-right diagonal line is still there

*QuireKit Classic display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C07/p08.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): Text can be entered in a diagonal-line cell and is preserved in the export, but neither the cell floating toolbar's border dropdown nor the table handle menu has a diagonal line option, so the diagonal line cannot be removed

**Export check** (Partial): The text of the first cell was changed; the upper-left diagonal line is still there and the upper-right diagonal line is still there; reflected: header text changed, missing: diagonal line deleted

*WPS Office (web) display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WPS Office (web) p08](https://quirekit.github.io/docx-bench/img/kdocs/C07/p08.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The top-left diagonal line and the backslash diagonal line in the last row are both shown, with consistent text positions.

**Editing** (UI verdict: Partial): The text in the diagonal-header cell can be edited directly; the "Diagonal Down Border" in the table border menu and the Borders and Shading dialog only draws the diagonal line again (exported tl2br becomes 1.5 pt), and there is no separate entry to remove it; the only way is to apply "No Border" to the cell and then "Outside Borders", which gives tl2br nil in the export, but the line weight of the four borders changes to 1.5 pt

**Export check** (Preserved): The text of the first cell was changed; the upper-left diagonal line was deleted and the upper-right diagonal line is still there

*MROffice display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C07/p08.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: Neither diagonal header is shown; after export the diagonal lines are also lost in Word

**Editing** (UI verdict: Unavailable): The diagonal line of the diagonal header is not displayed, and Table Properties → Borders has no diagonal line option either; the header text can be edited (部门→单位), but the diagonal line cannot be removed

**Export check** (Partial): The text of the first cell was changed; both diagonal lines are absent from the export, which looks more like a loss on import than deleting one line

*LibreOffice display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p08.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p08.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: Neither diagonal line of the top-left and backslash cells is shown; export loses tl2br/tr2bl, and the diagonal lines also disappear in Word.

**Editing** (UI verdict: Unavailable): Neither the top-left diagonal line nor the backslash diagonal line is shown; the cell is only plain text; the border dialog has no diagonal line option either, so diagonal lines cannot be changed or deleted.

**Export check** (Not reflected): The text of the first cell was not changed; both diagonal lines are absent from the export, which looks more like a loss on import than deleting one line

*WordCraft display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p08.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C07/reopen/export/p08.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Both the top-left diagonal line and the backslash diagonal line are shown. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Partial): The text in the diagonal-header cell can be edited directly ("部门" changed to "部门名称") and is preserved; there is no usable entry to remove the diagonal line: Table Design → Borders → Diagonal Down Border can only add (when no cell is selected it is added to every cell of the whole table), and after selecting a cell, "No Border" clears the inner borders of the whole table, so the result of removing the diagonal line was not preserved

**Export check** (Partial): The text of the first cell was changed; the upper-left diagonal line is still there and the upper-right diagonal line is still there; reflected: header text changed, missing: diagonal line deleted

*GenOffice display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C07/p08.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: Neither the top-left diagonal line nor the backslash diagonal line of the diagonal header is shown. Round trip: both cell diagonal lines (top-left and backslash) are lost.

**Engine sample · edit**: Same as ONLYOFFICE: the diagonal line of the diagonal header is not shown; neither the right-click menu nor table advanced settings → Borders & Background has a diagonal border

*Euro-Office display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C07/p07.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C07/reopen/export/p08.webp)

*Euro-Office before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/euro-office/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/euro-office/C07/edit/C07-05-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Neither diagonal header is shown; after the round trip the diagonal lines are still there in Word; round trip: the cell diagonal lines are lost

**Editing** (UI verdict: Unavailable): The diagonal line of the diagonal header is not displayed; neither the table right-click menu nor the Borders and Background in advanced table settings has a diagonal border, so it cannot be changed

**Export check** (Not reflected): The text of the first cell was not changed; both diagonal lines are absent from the export, which looks more like a loss on import than deleting one line

*ONLYOFFICE display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p08.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p08.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p08.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Both the top-left diagonal line and the backslash diagonal line are shown.

**Editing** (UI verdict: Partial): The diagonal-header text can be edited (typing after "季度" succeeded); "More → Borders" has only All borders/Outside borders/Inside borders/Top border/Bottom border/Left border/Right border/No borders/Border Color/Border Color/Border style/Border width, with no diagonal line, so the diagonal line cannot be removed

**Export check** (Partial): The text of the first cell was changed; the upper-left diagonal line is still there and the upper-right diagonal line is still there; reflected: header text changed, missing: diagonal line deleted

*docx-editor display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p08.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Both the top-left diagonal line and the backslash diagonal line are shown.

**Editing** (UI verdict: Editable): set the run text in the diagonal header cell changes "季度" to "月份", and set cell border.tl2br=none removes the top-left diagonal line

**Export check** (Preserved): The text of the first cell was changed; the upper-left diagonal line was deleted and the upper-right diagonal line is still there

*OfficeCLI display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C07/p10.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Neither the top-left diagonal line nor the backslash diagonal line in the last row is shown; the diagonal lines are lost after export.

**Editing** (UI verdict: Unavailable): The diagonal line of the diagonal header is not displayed, and neither the Table tab nor the right-click menu has a diagonal line or diagonal border entry

**Export check** (Not reflected): The text of the first cell was not changed; both diagonal lines are absent from the export, which looks more like a loss on import than deleting one line

*Univer display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C07/p08.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p08.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Neither the top-left diagonal line nor the backslash diagonal line in the last row is shown; the diagonal lines are lost in export.

**Editing** (UI verdict: Unavailable): Neither diagonal line of the diagonal header is displayed, and the table floating toolbar and right-click menu have no diagonal line entry either

**Export check** (Not reflected): The text of the first cell was not changed; both diagonal lines are absent from the export, which looks more like a loss on import than deleting one line

*JitWord display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p05.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p05.webp)

[← C07-04 Nested tables](https://quirekit.github.io/docx-bench/en/probes/C07-04/index.md) · [C07-06 Cell margins, vertical alignment and text direction →](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
