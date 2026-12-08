# QuireKit Classic: fixing what the benchmark found

> HTML: https://quirekit.github.io/docx-bench/en/classic-progress/ · zh-CN: https://quirekit.github.io/docx-bench/classic-progress/index.md · en: https://quirekit.github.io/docx-bench/en/classic-progress/index.md

This round found 46 shortcomings in QuireKit Classic. We are closing them, common and ordinary features first, and tick each one here as its fix lands.

**37 / 46** fixed on QuireKit main · updated 2026-12-08 · tested version main 0402ffd43f

A tick means the fix has landed in QuireKit's code, not that the benchmark has confirmed it. The scores on this site stay those of the tested version; fixed items are re-tested in the next round and only then counted. Rare features are scheduled as needed.

## Display: common and ordinary features 19 / 27

- Comma-style emphasis marks are not shown[C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- Text after level-2 and level-4 numbers starts left of where Word puts it[C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- In unequal-width columns the second column wraps at the wrong width[C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-09
- Conflicting borders do not resolve as in Word; banded shading shows as a solid colour[C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-08
- Chart third-series colour and axis tick interval differ from Word[C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- Pie chart data label positions differ from Word[C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-07
- Paragraph formatting changes have no change bar[C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-07
- Skewed fractions in inline equations are too small[C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-07
- Nested fractions shrink too far and equation spacing is tight[C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-08
- Outline[C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-09
- Lines indented around a drop cap[C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-08
- Table style first column and total row Chinese text not bold; thin gaps in header row shading[C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-07
- Positioning and wrapping of floating tables[C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-09
- The first index entry is split[C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-08
- Display and export of move revisions[C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-09
- Enclosed characters[C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-09
- Horizontal in vertical[C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-09
- Two lines in one[C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-09
- Combine characters[C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-09
- Gradient and pattern fills[C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#classic)CommonTo do
- Legacy VML shapes[C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#classic)CommonTo do
- Tracked changes are coloured by type instead of by author[C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#classic)CommonTo do
- Synthetic bold inside content controls looks too thin[C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#classic)CommonTo do
- The first line of a paragraph anchoring a right-column text box stays in the left column[C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#classic)OrdinaryTo do
- A rotated picture moves out of its table cell[C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#classic)OrdinaryTo do
- WordArt fills[C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#classic)OrdinaryTo do
- Vertical text[C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#classic)OrdinaryTo do

## Display: rare features 1 / 1

- Right-to-left text and mixed-direction order[C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#classic)RareFixed, to be re-tested next round · 2026-12-09

## Editing: common features not yet editable in the UI 12 / 13

- No setting for document-level punctuation compression[C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-07
- No spacing before and after in style settings[C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- Clear formatting also resets the paragraph style to Normal[C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- No gutter setting[C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- The type of an existing section break cannot be changed[C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- Page number format and start value have no effect[C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- Using the ribbon in the footer leaves the footer[C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- Cannot click into a table in the header[C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- Changing the header border leaves the header[C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- No AutoFit to contents for tables[C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- Square and top-and-bottom pictures snap back after dragging[C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-06
- Export fails after setting a text box to move with text[C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#classic)OrdinaryFixed, to be re-tested next round · 2026-12-06
- The font list lacks SimHei and Arial[C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md#classic)CommonTo do

## Export: changed in the UI but not fully exported 5 / 5

- Raised character position is not in the export[C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-08
- Condensed character spacing is not in the export[C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-07
- The hanging indent is written to the adjacent paragraph[C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-08
- Row-level centring remains and may override the table's right alignment[C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-07
- Word cannot open the export after editing the footnote and endnote document[C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#classic)CommonFixed, to be re-tested next round · 2026-12-07

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
