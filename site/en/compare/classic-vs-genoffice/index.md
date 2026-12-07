# QuireKit Classic vs GenOffice: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/classic-vs-genoffice/ · zh-CN: https://quirekit.github.io/docx-bench/compare/classic-vs-genoffice/index.md · en: https://quirekit.github.io/docx-bench/en/compare/classic-vs-genoffice/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) | **84.9** | 84.3 | 76.0 | 99.7 | 88.7 | 73.8 | 66.7 | main 0402ffd43f |
| 2 | [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) | **77.2** | 69.1 | 75.3 | 100.0 | 71.5 | 63.1 | 66.7 | 0.14.96 |

The table lists only the 65 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, QuireKit Classic leads by 147 weight points and GenOffice by 75. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | QuireKit Classic | GenOffice | QuireKit Classic | GenOffice | QuireKit Classic | GenOffice |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | Correct | Wrong | Partial | Editable | same |  |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | Wrong | Correct | Partial | Editable | same |  |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | Correct | Wrong | Partial | Editable | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | Correct | Deviation | Partial | Editable | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | same |  | Partial | Editable | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | Deviation | Correct | Editable | Partial | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Editable | Partial | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | Correct | Deviation | Preserved only | Editable | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | Correct | Deviation | Preserved only | Editable | same |  |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) | Common | same |  | Partial | Editable | same |  |
| [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | same |  | Partial | Editable | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | same |  | Editable | Partial | same |  |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Correct | Wrong | same |  | same |  |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) | Ordinary | Deviation | Correct | same |  | Partial | Preserved |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Correct | Wrong | Partial | Damaged | same |  |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) | Common | same |  | Partial | Editable | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | Missing | Deviation | same |  | same |  |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) | Ordinary | Missing | Deviation | same |  | same |  |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Missing | Correct | same |  | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | Wrong | Correct | same |  | same |  |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |

## Screenshots, probe by probe

*C01-05 Superscript and subscript, raised and lowered position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C01/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C01/p05.webp)

*C01-05 Superscript and subscript, raised and lowered position: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-06-after.webp)

*C01-08 Character border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C01/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C01/p08.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C01/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C01/p09.webp)

*C01-09 Emphasis mark: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-09-after.webp)

*C02-01 Alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C02/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C02/p01.webp)

*C02-05 Tab stops: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C02/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C02/p05.webp)

*C02-05 Tab stops: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-05-after.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C02/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C02/p06.webp)

*C02-09 Asian typography: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C02/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C02/p13.webp)

*C02-09 Asian typography: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-09-after.webp)

*C03-02 Document defaults and the Normal style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C03/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C03/p02.webp)

*C03-02 Document defaults and the Normal style: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-02-after.webp)

*C03-03 Character styles and linked styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C03/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C03/p03.webp)

*C03-04 Table styles and conditional formatting: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C03/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C03/p04.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C03/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C03/p05.webp)

*C03-05 Direct formatting overriding styles: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-05-after.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C04/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C04/p02.webp)

*C04-02 Chinese numbering: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-after.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C04/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C04/p03.webp)

*C04-03 Heading numbering linked to heading styles: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-after.webp)

*C04-05 Legal-style numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C04/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C04/p05.webp)

*C04-05 Legal-style numbering: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C04/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)

*C04-06 Bullets: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C05/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)

*C05-06 Page border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C05/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C05/p11.webp)

*C05-07 Line numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C05/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C05/p12.webp)

*C06-01 Different first page: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)

*C06-01 Different first page: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-after.webp)

*C06-02 Different odd and even: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)

*C06-02 Different odd and even: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)

*C06-03 Link to previous section and unlink: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C06/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C06/p05.webp)

*C06-03 Link to previous section and unlink: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)

*C06-04 Page number format and restart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)

*C06-05 Page X of Y: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-05-after.webp)

*C06-07 Header border line and distance from the edge: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)

*C07-01 Horizontal and vertical merging: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C07/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C07/p01.webp)

*C07-01 Horizontal and vertical merging: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)

*C07-03 Rows breaking across pages and not breaking: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C07/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C07/p04.webp)

*C07-07 Fixed column width and autofit to contents.: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C07/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C07/p10.webp)

*C07-07 Fixed column width and autofit to contents.: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-07-after.webp)

*C07-08 Floating tables and text wrapping: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C07/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C07/p11.webp)

*C07-09 Border conflicts and cell shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)

*C07-09 Border conflicts and cell shading: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-09-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)

*C07-11 Irregular table: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C07/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C07/p14.webp)

*C07-11 Irregular table: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-after.webp)

*C08-02 Wrapping style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C08/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C08/p02.webp)

*C08-03 Positioning base: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C08/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C08/p03.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C08/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)

*C08-05 Preset shapes with fill and line: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-after.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C08/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)

*C08-07 Group object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C08/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C08/p07.webp)

*C08-08 Text box and linked text boxes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C08/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C08/p08.webp)

*C08-08 Text box and linked text boxes: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-08-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-after.webp)

*C08-11 Drawing canvas: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C08/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C08/p11.webp)

*C09-01 Column chart and bar chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C09/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C09/p01.webp)

*C09-01 Column chart and bar chart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C09/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C09/p02.webp)

*C09-03 Pie and doughnut charts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C09/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C09/p03.webp)

*C09-03 Pie and doughnut charts: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-after.webp)

*C09-04 Scatter chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C09/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C09/p04.webp)

*C10-01 Table of contents: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C10/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C10/p01.webp)

*C10-01 Table of contents: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-after.webp)

*C10-02 Caption: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C10/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C10/p02.webp)

*C10-02 Caption: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C10/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C10/p03.webp)

*C10-03 Cross-reference: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-after.webp)

*C10-08 Index: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C10/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C10/p08.webp)

*C11-01 Footnote number format and per-page restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C11/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C11/p01.webp)

*C11-01 Footnote number format and per-page restart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-after.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)

*C11-02 Long footnote continued across pages: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C11/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)

*C11-04 Footnote separator and continuation separator: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C11/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C11/p07.webp)

*C12-02 Tracked formatting changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C12/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C12/p02.webp)

*C12-03 Moved tracked change: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C12/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C12/p03.webp)

*Round trip: QuireKit Classic's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word opening QuireKit Classic's as-opened export](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export/p03.webp)
- ![Word opening QuireKit Classic's edited export](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export-edited/p03.webp)

*C12-06 Multiple authors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C12/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C12/p06.webp)

*C12-06 Multiple authors: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-06-after.webp)

*C13-01 Inline equation: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C13/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C13/p04.webp)

*C13-04 Matrix and piecewise function: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-after.webp)

*C13-05 Integral, summation and limit: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C13/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C13/p05.webp)

*C13-06 Legacy equation object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C13/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C13/p06.webp)

*C13-06 Legacy equation object: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C14/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C14/edit/C14-01-after.webp)

*C14-02 Enclosed characters: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C14/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C14/p02.webp)

*C14-03 Horizontal in vertical: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C14/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C14/p03.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C14/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C14/p06.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C15/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C15/p01.webp)

*C15-03 Legacy form fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C15/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C15/p03.webp)

*C16-01 Right-to-left paragraphs and tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C16/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C16/p01.webp)

*C17-04 Theme: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C17/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C17/p04.webp)

[All deductions of QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md)[All deductions of GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
