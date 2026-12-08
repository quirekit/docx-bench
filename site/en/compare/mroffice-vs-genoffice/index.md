# MROffice vs GenOffice: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-genoffice/ · zh-CN: https://quirekit.github.io/docx-bench/compare/mroffice-vs-genoffice/index.md · en: https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-genoffice/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) | **79.0** | 70.8 | 78.8 | 100.0 | 74.6 | 60.7 | 83.3 | 0.1.10 |
| 2 | [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) | **77.2** | 69.1 | 75.3 | 100.0 | 71.5 | 63.1 | 66.7 | 0.14.96 |

The table lists only the 68 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, MROffice leads by 125 weight points and GenOffice by 105. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | MROffice | GenOffice | MROffice | GenOffice | MROffice | GenOffice |
| [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-02 Font size and Chinese size names](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | Deviation | Correct | Damaged | Editable | same |  |
| [C04-01 Multilevel list](https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | same |  | Editable | Partial | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | Wrong | Deviation | Editable | Partial | same |  |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | Wrong | Correct | Editable | Partial | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | Deviation | Missing | same |  | same |  |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | Wrong | Correct | same |  | same |  |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | Correct | Deviation | Damaged | Partial | same |  |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Editable | Partial | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | Correct | Deviation | Damaged | Editable | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | Wrong | Deviation | Damaged | Editable | same |  |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | same |  | Partial | Editable | same |  |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md) | Ordinary | Wrong | Deviation | same |  | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Correct | Wrong | same |  | same |  |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | Deviation | Wrong | Editable | Partial | same |  |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | Correct | Deviation | Editable | Preserved only | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | Correct | Wrong | Partial | Preserved only | same |  |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Wrong | Deviation | Editable | Partial | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | same |  | Partial | Editable | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Wrong | Deviation | same |  | same |  |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) | Common | same |  | Partial | Editable | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Deviation | Wrong | Editable | Damaged | same |  |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | Wrong | Deviation | same |  | same |  |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) | Ordinary | Missing | Deviation | same |  | same |  |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Deviation | Missing | same |  | same |  |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | Deviation | Correct | same |  | same |  |

## Screenshots, probe by probe

*C01-01 Separate East Asian and Latin fonts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C01/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C01/p01.webp)

*C01-01 Separate East Asian and Latin fonts: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-after.webp)

*C01-02 Font size and Chinese size names: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C01/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C01/p02.webp)

*C01-02 Font size and Chinese size names: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-02-after.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)

*C01-08 Character border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C01/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C01/p08.webp)

*C02-01 Alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C02/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C02/p01.webp)

*C02-02 Indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C02/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C02/p02.webp)

*C02-02 Indent: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-after.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C02/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C02/p06.webp)

*C02-10 Outline level: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C02/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C02/p14.webp)

*C03-01 Style inheritance chain: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C03/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C03/p01.webp)

*C03-01 Style inheritance chain: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-01-after.webp)

*C03-02 Document defaults and the Normal style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C03/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C03/p02.webp)

*C03-02 Document defaults and the Normal style: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-02-after.webp)

*C03-04 Table styles and conditional formatting: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C03/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C03/p04.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C03/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C03/p05.webp)

*C03-05 Direct formatting overriding styles: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-05-after.webp)

*C04-01 Multilevel list: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C04/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C04/p01.webp)

*C04-01 Multilevel list: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-01-after.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C04/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C04/p02.webp)

*C04-02 Chinese numbering: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-after.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C04/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C04/p03.webp)

*C04-03 Heading numbering linked to heading styles: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-after.webp)

*C04-05 Legal-style numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C04/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C04/p05.webp)

*C04-05 Legal-style numbering: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C04/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)

*C04-06 Bullets: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)

*C04-07 Tab and space after the number: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C04/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C04/p07.webp)

*C05-02 Margins and gutter: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C05/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C05/p04.webp)

*C05-02 Margins and gutter: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-after.webp)

*C05-03 Section break types: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C05/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C05/p05.webp)

*C05-03 Section break types: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-after.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C05/p08.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)

*C05-05 Document grid: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C05/p09.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C05/p10.webp)

*C05-06 Page border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C05/p10.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C05/p11.webp)

*C05-09 Text watermark and picture watermark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C05/p14.webp)
- ![GenOffice p15](https://quirekit.github.io/docx-bench/img/genoffice/C05/p15.webp)

*C06-01 Different first page: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)

*C06-01 Different first page: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-after.webp)

*C06-02 Different odd and even: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)

*C06-02 Different odd and even: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)

*C06-03 Link to previous section and unlink: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C06/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C06/p05.webp)

*C06-03 Link to previous section and unlink: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)

*C06-04 Page number format and restart: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)

*C06-05 Page X of Y: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-05-after.webp)

*C06-07 Header border line and distance from the edge: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)

*C06-07 Header border line and distance from the edge: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-07-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-after.webp)

*C07-01 Horizontal and vertical merging: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C07/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C07/p01.webp)

*C07-01 Horizontal and vertical merging: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)

*C07-03 Rows breaking across pages and not breaking: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C07/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C07/p04.webp)

*C07-06 Cell margins, vertical alignment and text direction: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C07/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C07/p09.webp)

*C07-09 Border conflicts and cell shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)

*C07-09 Border conflicts and cell shading: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-09-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)

*C07-10 Table alignment and indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C07/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C07/p13.webp)

*C07-10 Table alignment and indent: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-10-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-after.webp)

*C07-11 Irregular table: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C07/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C07/p14.webp)

*C07-11 Irregular table: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-11-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-after.webp)

*C08-04 Crop, rotate and flip: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C08/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C08/p04.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C08/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)

*C08-05 Preset shapes with fill and line: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-after.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C08/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)

*C08-07 Group object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C08/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C08/p07.webp)

*C08-11 Drawing canvas: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C08/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C08/p11.webp)

*C08-12 VML legacy shapes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C08/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C08/p12.webp)

*C08-12 VML legacy shapes: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-12-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-after.webp)

*C09-01 Column chart and bar chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C09/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C09/p01.webp)

*C09-01 Column chart and bar chart: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C09/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C09/p02.webp)

*C09-02 Line chart and combo chart: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C09/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C09/p03.webp)

*C09-03 Pie and doughnut charts: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-after.webp)

*C09-04 Scatter chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C09/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C09/p04.webp)

*C10-01 Table of contents: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C10/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C10/p01.webp)

*C10-01 Table of contents: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-after.webp)

*C10-05 Date and document property fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C10/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C10/p05.webp)

*C10-08 Index: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C10/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C10/p08.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)

*C11-02 Long footnote continued across pages: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C11/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)

*C11-03 Endnote position: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-03-after.webp)

*C11-04 Footnote separator and continuation separator: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C11/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C11/p07.webp)

*C12-01 Insertion and deletion tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C12/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C12/p01.webp)

*C12-01 Insertion and deletion tracked changes: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-01-after.webp)

*C12-02 Tracked formatting changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C12/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C12/p02.webp)

*C12-03 Moved tracked change: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C12/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C12/p03.webp)

*C12-06 Multiple authors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C12/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C12/p06.webp)

*C12-06 Multiple authors: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-06-after.webp)

*C13-01 Inline equation: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)

*C13-03 Fraction, radical, superscript/subscript: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C13/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C13/p03.webp)

*C13-03 Fraction, radical, superscript/subscript: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-03-after.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C13/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C13/p04.webp)

*C13-04 Matrix and piecewise function: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-04-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-after.webp)

*C13-05 Integral, summation and limit: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C13/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C13/p05.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C14/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C14/edit/C14-01-after.webp)

*C14-02 Enclosed characters: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C14/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C14/p02.webp)

*C14-03 Horizontal in vertical: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C14/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C14/p03.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C14/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C14/p06.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C15/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C15/p01.webp)

*C15-02 Repeating section content control: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C15/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C15/p02.webp)

*C15-03 Legacy form fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C15/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C15/p03.webp)

*C16-01 Right-to-left paragraphs and tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C16/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C16/p01.webp)

[All deductions of MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md)[All deductions of GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
