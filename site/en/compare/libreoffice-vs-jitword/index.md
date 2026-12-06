# LibreOffice vs JitWord: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-jitword/ · zh-CN: https://quirekit.github.io/docx-bench/compare/libreoffice-vs-jitword/index.md · en: https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-jitword/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) | **80.1** | 76.9 | 86.3 | 78.7 | 76.4 | 77.4 | 100.0 | 26.8.3 |
| 2 | [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) | **38.5** | 36.3 | 34.2 | 50.5 | 39.1 | 28.0 | 66.7 | 4.4 |

The table lists only the 97 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, LibreOffice leads by 465 weight points and JitWord by 42. Click a probe for both sides' screenshots and reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | LibreOffice | JitWord | LibreOffice | JitWord | LibreOffice | JitWord |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md) | Ordinary | Correct | Deviation | same |  | Preserved | Partial |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Correct | Missing | same |  | Preserved | Lost |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | Deviation | Missing | Editable | Unavailable | Preserved | Lost |
| [C01-10 Hidden text](https://quirekit.github.io/docx-bench/en/probes/C01-10/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) | Ordinary | Deviation | Missing | same |  | Preserved | Lost |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C02-03 Line spacing](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md) | Common | Correct | Deviation | Partial | Editable | same |  |
| [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md) | Common | Correct | Deviation | Editable | Partial | Preserved | Partial |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | Correct | Wrong | Editable | Unavailable | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Correct | Wrong | Editable | Partial | Partial | Lost |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md) | Common | Correct | Missing | Partial | Unavailable | Preserved | Lost |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | same |  | Partial | Unavailable | same |  |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | same |  | Editable | Partial | Preserved | Lost |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md) | Common | Deviation | Correct | Editable | Preserved only | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Editable | Preserved only | Partial | Preserved |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Partial |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C04-04 Continue numbering and restart](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md) | Common | same |  | Partial | Editable | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | Correct | Deviation | Editable | Preserved only | Preserved | Partial |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | Deviation | Wrong | Editable | Partial | same |  |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Partial |
| [C05-01 Mixed paper sizes and orientations](https://quirekit.github.io/docx-bench/en/probes/C05-01/index.md) | Common | Correct | Missing | Editable | Unavailable | same |  |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md) | Common | Correct | Missing | Editable | Partial | same |  |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | same |  | Partial | Unavailable | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Deviation | Missing | Partial | Unavailable | same |  |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | Correct | Missing | Partial | Unavailable | same |  |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md) | Ordinary | Correct | Missing | same |  | Preserved | Lost |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md) | Common | Correct | Missing | Editable | Unavailable | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | Correct | Missing | Partial | Unavailable | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | Correct | Missing | Editable | Unavailable | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | Correct | Missing | Editable | Unavailable | same |  |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) | Common | Correct | Missing | Editable | Unavailable | Preserved | Partial |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | Correct | Deviation | Editable | Unavailable | same |  |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md) | Common | Correct | Missing | same |  | Preserved | Partial |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md) | Ordinary | Correct | Missing | same |  | Preserved | Lost |
| [C07-04 Nested tables](https://quirekit.github.io/docx-bench/en/probes/C07-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md) | Ordinary | Correct | Wrong | same |  | Partial | Preserved |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | same |  | Editable | Preserved only | Partial | Preserved |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | Correct | Wrong | Editable | Partial | Preserved | Partial |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | Deviation | Wrong | Editable | Partial | Partial | Lost |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Lost |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | Correct | Deviation | same |  | Preserved | Partial |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | Correct | Wrong | Editable | Partial | Lost | Partial |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | same |  | same |  | Partial | Lost |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | Deviation | Missing | Editable | Unavailable | Partial | Lost |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | Correct | Missing | Editable | Unavailable | Preserved | Lost |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | Correct | Missing | Editable | Unavailable | Preserved | Lost |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | Correct | Missing | Editable | Unavailable | Preserved | Lost |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) | Ordinary | Correct | Missing | same |  | Preserved | Lost |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) | Common | Wrong | Correct | Partial | Preserved only | Lost | Partial |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) | Common | Wrong | Correct | Editable | Preserved only | Lost | Partial |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md) | Ordinary | Correct | Wrong | same |  | Partial | Lost |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Correct | Deviation | same |  | Preserved | Partial |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | same |  | Partial | Unavailable | Partial | Lost |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Deviation | Missing | Editable | Unavailable | Partial | Lost |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | Correct | Missing | Editable | Unavailable | Partial | Lost |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Deviation | Missing | same |  | Partial | Lost |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | same |  | Partial | Unavailable | Preserved | Lost |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md) | Common | same |  | Partial | Unavailable | Preserved | Lost |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | same |  | Editable | Partial | Partial | Corrupted |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md) | Common | same |  | Editable | Partial | Preserved | Corrupted |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) | Common | same |  | Editable | Partial | Partial | Corrupted |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | same |  | Editable | Partial | Partial | Corrupted |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Deviation | Correct | Editable | Partial | Partial | Corrupted |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) | Common | same |  | Partial | Unavailable | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | same |  | Partial | Unavailable | same |  |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) | Ordinary | Correct | Missing | same |  | Preserved | Lost |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md) | Ordinary | Correct | Missing | same |  | Partial | Lost |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | same |  | Editable | Preserved only | Preserved | Lost |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Correct | Missing | same |  | Preserved | Lost |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | Correct | Wrong | same |  | Partial | Lost |
| [C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md) | Ordinary | Correct | Missing | same |  | Partial | Lost |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C17-03 Document properties and custom properties](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md) | Ordinary | Deviation | Correct | same |  | Partial | Lost |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md) | Ordinary | same |  | same |  | Preserved | Partial |

[All deductions of LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md)[All deductions of JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
