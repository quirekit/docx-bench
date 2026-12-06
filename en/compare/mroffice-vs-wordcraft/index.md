# MROffice vs WordCraft: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-wordcraft/ · zh-CN: https://quirekit.github.io/docx-bench/compare/mroffice-vs-wordcraft/index.md · en: https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-wordcraft/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) | **79.1** | 70.9 | 78.8 | 100.0 | 75.0 | 60.0 | 83.3 | 0.1.10 |
| 2 | [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) | **78.4** | 72.9 | 77.4 | 93.8 | 75.0 | 67.9 | 66.7 | 0.20.1 |

The table lists only the 69 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, MROffice leads by 135 weight points and WordCraft by 108. Click a probe for both sides' screenshots and reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | MROffice | WordCraft | MROffice | WordCraft | MROffice | WordCraft |
| [C01-02 Font size and Chinese size names](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | Correct | Deviation | same |  | Preserved | Partial |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | Correct | Deviation | Editable | Preserved only | same |  |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) | Ordinary | Deviation | Wrong | same |  | Preserved | Partial |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | Deviation | Correct | Editable | Partial | same |  |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | same |  | Damaged | Partial | same |  |
| [C04-01 Multilevel list](https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | same |  | same |  | Preserved | Partial |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | Wrong | Correct | Editable | Partial | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) | Ordinary | Missing | Correct | same |  | same |  |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | same |  | same |  | Preserved | Partial |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | same |  | Damaged | Editable | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | same |  | Damaged | Editable | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | Wrong | Correct | same |  | same |  |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) | Common | Correct | Deviation | Partial | Editable | same |  |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) | Common | Correct | Missing | Partial | Unavailable | Preserved | Lost |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Editable | Damaged | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md) | Ordinary | Wrong | Deviation | same |  | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | Correct | Wrong | Editable | Partial | Preserved | Partial |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Partial |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | Wrong | Correct | Partial | Editable | same |  |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Correct | Deviation | same |  | Preserved | Partial |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | same |  | same |  | Preserved | Partial |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | Correct | Deviation | Editable | Preserved only | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | Correct | Wrong | Partial | Preserved only | same |  |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Partial |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | Wrong | Deviation | Partial | Editable | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Wrong | Deviation | same |  | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | Wrong | Correct | same |  | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Wrong | Deviation | same |  | same |  |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) | Common | same |  | Partial | Editable | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | Wrong | Deviation | same |  | Preserved | Partial |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Wrong | Deviation | same |  | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |

[All deductions of MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md)[All deductions of WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
