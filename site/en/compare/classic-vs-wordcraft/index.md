# QuireKit Classic vs WordCraft: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/classic-vs-wordcraft/ · zh-CN: https://quirekit.github.io/docx-bench/compare/classic-vs-wordcraft/index.md · en: https://quirekit.github.io/docx-bench/en/compare/classic-vs-wordcraft/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) | **84.9** | 84.3 | 76.0 | 99.7 | 88.7 | 73.8 | 66.7 | main 0402ffd43f |
| 2 | [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) | **78.4** | 72.9 | 77.4 | 93.8 | 75.0 | 67.9 | 66.7 | 0.20.1 |

The table lists only the 64 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, QuireKit Classic leads by 146 weight points and WordCraft by 75. Click a probe for both sides' screenshots and reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | QuireKit Classic | WordCraft | QuireKit Classic | WordCraft | QuireKit Classic | WordCraft |
| [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | Correct | Deviation | same |  | Preserved | Partial |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | Wrong | Deviation | Partial | Preserved only | same |  |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | Correct | Wrong | Partial | Editable | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) | Ordinary | Deviation | Wrong | same |  | Preserved | Partial |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | Correct | Wrong | Partial | Editable | same |  |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | same |  | Editable | Partial | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | Correct | Wrong | same |  | Preserved | Partial |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | Correct | Deviation | same |  | Preserved | Partial |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | Correct | Wrong | same |  | Preserved | Partial |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) | Common | Correct | Deviation | Partial | Editable | same |  |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) | Common | Correct | Missing | Partial | Unavailable | Preserved | Lost |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) | Common | same |  | Partial | Editable | same |  |
| [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Editable | Damaged | same |  |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | same |  | Partial | Editable | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Partial |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Correct | Deviation | same |  | Preserved | Partial |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | Missing | Deviation | Partial | Editable | Preserved | Partial |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Partial |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | same |  | Editable | Partial | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) | Ordinary | Deviation | Correct | same |  | Partial | Preserved |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | same |  | Partial | Editable | same |  |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) | Common | same |  | Partial | Editable | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | Missing | Deviation | same |  | Preserved | Partial |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Missing | Deviation | same |  | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | Wrong | Deviation | same |  | same |  |

[All deductions of QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md)[All deductions of WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
