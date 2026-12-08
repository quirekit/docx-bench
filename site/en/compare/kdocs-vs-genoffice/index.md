# WPS Office (web) vs GenOffice: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-genoffice/ · zh-CN: https://quirekit.github.io/docx-bench/compare/kdocs-vs-genoffice/index.md · en: https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-genoffice/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) | **82.5** | 85.6 | 67.1 | 97.7 | 88.2 | 79.1 | 83.3 | 2026-12 |
| 2 | [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) | **76.9** | 68.7 | 75.3 | 100.0 | 71.5 | 61.6 | 66.7 | 0.14.96 |

The table lists only the 75 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, WPS Office (web) leads by 146 weight points and GenOffice by 112. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | WPS Office (web) | GenOffice | WPS Office (web) | GenOffice | WPS Office (web) | GenOffice |
| [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md) | Common | Wrong | Correct | same |  | same |  |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | Correct | Wrong | Partial | Editable | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) | Ordinary | Wrong | Deviation | same |  | same |  |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Correct | Wrong | Preserved only | Editable | same |  |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md) | Common | same |  | Partial | Editable | same |  |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | same |  | Editable | Partial | Partial | Preserved |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | Wrong | Correct | same |  | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | same |  | Editable | Partial | same |  |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | Correct | Deviation | Damaged | Editable | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | Correct | Deviation | Partial | Editable | same |  |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | same |  | Partial | Editable | same |  |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) | Common | same |  | Partial | Editable | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | same |  | Partial | Editable | same |  |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | Deviation | Wrong | Editable | Partial | same |  |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Correct | Wrong | same |  | same |  |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | same |  | Editable | Partial | Partial | Preserved |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | Correct | Wrong | Partial | Editable | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md) | Common | same |  | same |  | Partial | Preserved |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | Deviation | Correct | same |  | Partial | Preserved |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) | Common | Correct | Deviation | Unavailable | Editable | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Correct | Deviation | Damaged | Editable | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | Deviation | Correct | Editable | Partial | same |  |
| [C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md) | Rare | Deviation | Correct | same |  | same |  |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md) | Ordinary | Deviation | Correct | same |  | same |  |

## Screenshots, probe by probe

*C01-01 Separate East Asian and Latin fonts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C01/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C01/p01.webp)

*C01-01 Separate East Asian and Latin fonts: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-after.webp)

*C01-03 Underline type: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C01/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C01/p03.webp)

*C01-05 Superscript and subscript, raised and lowered position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C01/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C01/p05.webp)

*C01-05 Superscript and subscript, raised and lowered position: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C01/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C01/p07.webp)

*C01-07 Highlight and character shading: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-07-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-07-after.webp)

*C01-08 Character border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![WPS Office (web) p08](https://quirekit.github.io/docx-bench/img/kdocs/C01/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C01/p08.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C01/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C01/p09.webp)

*C01-09 Emphasis mark: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-09-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-09-after.webp)

*C01-12 Text effects: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C01/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C01/p12.webp)

*C02-02 Indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C02/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C02/p02.webp)

*C02-02 Indent: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-after.webp)

*C02-05 Tab stops: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C02/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C02/p05.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C02/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C02/p06.webp)

*C02-06 Paragraph borders and shading: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-06-after.webp)

*C02-07 Pagination control: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C02/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C02/p07.webp)

*C02-07 Pagination control: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-07-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-07-after.webp)

*C02-08 Drop cap and in margin: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C02/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C02/p12.webp)

*C02-09 Asian typography: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C02/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C02/p13.webp)

*C02-10 Outline level: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C02/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C02/p14.webp)

*C03-04 Table styles and conditional formatting: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C03/p05.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C03/p04.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C03/p06.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C03/p05.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C04/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C04/p02.webp)

*C04-02 Chinese numbering: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-after.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C04/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C04/p03.webp)

*C04-03 Heading numbering linked to heading styles: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-after.webp)

*C04-05 Legal-style numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C04/p06.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C04/p05.webp)

*C04-05 Legal-style numbering: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C04/p07.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)

*C04-06 Bullets: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C04/reopen/export/p06.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C04/reopen/export-edited/p06.webp)

*C05-03 Section break types: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C05/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C05/p05.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C05/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)

*C05-05 Document grid: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WPS Office (web) p11](https://quirekit.github.io/docx-bench/img/kdocs/C05/p11.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C05/p10.webp)

*C05-05 Document grid: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-05-after.webp)

*C05-06 Page border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C05/p12.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C05/p11.webp)

*C05-07 Line numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C05/p13.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C05/p12.webp)

*C05-08 Page vertical alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C05/p14.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C05/p13.webp)

*C05-09 Text watermark and picture watermark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WPS Office (web) p16](https://quirekit.github.io/docx-bench/img/kdocs/C05/p16.webp)
- ![GenOffice p15](https://quirekit.github.io/docx-bench/img/genoffice/C05/p15.webp)

*C05-09 Text watermark and picture watermark: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-09-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-09-after.webp)

*C06-01 Different first page: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)

*C06-02 Different odd and even: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)

*C06-02 Different odd and even: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)

*C06-03 Link to previous section and unlink: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C06/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C06/p05.webp)

*C06-03 Link to previous section and unlink: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)

*C06-04 Page number format and restart: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-04-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WPS Office (web) p11](https://quirekit.github.io/docx-bench/img/kdocs/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)

*C06-05 Page X of Y: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-05-after.webp)

*C06-07 Header border line and distance from the edge: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)

*C06-07 Header border line and distance from the edge: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-07-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-after.webp)

*C07-01 Horizontal and vertical merging: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C07/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C07/p01.webp)

*C07-01 Horizontal and vertical merging: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)

*C07-03 Rows breaking across pages and not breaking: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C07/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C07/p04.webp)

*C07-06 Cell margins, vertical alignment and text direction: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C07/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C07/p09.webp)

*C07-06 Cell margins, vertical alignment and text direction: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-06-after.webp)

*C07-07 Fixed column width and autofit to contents.: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WPS Office (web) p10](https://quirekit.github.io/docx-bench/img/kdocs/C07/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C07/p10.webp)

*C07-07 Fixed column width and autofit to contents.: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-07-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-07-after.webp)

*C07-09 Border conflicts and cell shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)

*C07-09 Border conflicts and cell shading: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-09-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)

*C07-11 Irregular table: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C07/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C07/p14.webp)

*C07-11 Irregular table: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-11-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-after.webp)

*C08-01 In-line pictures: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C08/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C08/p01.webp)

*C08-01 In-line pictures: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-01-after.webp)

*C08-02 Wrapping style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C08/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C08/p02.webp)

*C08-02 Wrapping style: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-after.webp)

*C08-04 Crop, rotate and flip: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C08/p05.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C08/p04.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C08/p06.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)

*C08-05 Preset shapes with fill and line: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-after.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C08/p07.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)

*C08-07 Group object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![WPS Office (web) p08](https://quirekit.github.io/docx-bench/img/kdocs/C08/p08.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C08/p07.webp)

*C08-08 Text box and linked text boxes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C08/p09.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C08/p08.webp)

*C08-08 Text box and linked text boxes: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-08-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-after.webp)

*C08-09 SmartArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![WPS Office (web) p10](https://quirekit.github.io/docx-bench/img/kdocs/C08/p10.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C08/p09.webp)

*C08-10 WordArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WPS Office (web) p11](https://quirekit.github.io/docx-bench/img/kdocs/C08/p11.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C08/p10.webp)

*C08-11 Drawing canvas: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C08/p12.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C08/p11.webp)

*C08-12 VML legacy shapes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C08/p13.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C08/p12.webp)

*C08-12 VML legacy shapes: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-12-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-after.webp)

*C09-01 Column chart and bar chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C09/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C09/p01.webp)

*C09-02 Line chart and combo chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C09/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C09/p02.webp)

*C10-02 Caption: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C10/p02.webp)

*C10-02 Caption: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C10/p03.webp)

*C10-03 Cross-reference: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-after.webp)

*C11-01 Footnote number format and per-page restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C11/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C11/p01.webp)

*C11-01 Footnote number format and per-page restart: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-after.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)

*C11-02 Long footnote continued across pages: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p03.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p03.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C11/p05.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)

*C11-03 Endnote position: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-03-after.webp)

*C11-04 Footnote separator and continuation separator: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C11/p06.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C11/p07.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p07.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p07.webp)

*C12-01 Insertion and deletion tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C12/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C12/p01.webp)

*C12-03 Moved tracked change: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C12/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C12/p03.webp)

*C12-04 Table row insert and delete tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C12/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C12/p04.webp)

*C12-05 Comments, replies and resolved: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C12/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C12/p05.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export/p05.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export-edited/p05.webp)

*C12-06 Multiple authors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C12/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C12/p06.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export/p06.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export-edited/p06.webp)

*C13-01 Inline equation: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)

*C13-03 Fraction, radical, superscript/subscript: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C13/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C13/p03.webp)

*C13-03 Fraction, radical, superscript/subscript: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-03-after.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C13/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C13/p04.webp)

*C13-05 Integral, summation and limit: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C13/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C13/p05.webp)

*C13-05 Integral, summation and limit: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-05-after.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C14/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C14/edit/C14-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C14/edit/C14-01-after.webp)

*C14-02 Enclosed characters: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C14/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C14/p02.webp)

*C14-04 Combine characters (two lines in one): display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C14/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C14/p04.webp)

*C14-05 Combine characters (merged characters): display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C14/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C14/p05.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C15/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C15/p01.webp)

*C15-01 Content controls: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C15/edit/C15-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-after.webp)

*C16-03 Complex scripts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C16/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C16/p03.webp)

*C17-02 Compatibility mode: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C17/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C17/p02.webp)

[All deductions of WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md)[All deductions of GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
