# WPS Office (desktop) vs WPS Office (web): DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/wps-vs-kdocs/ · zh-CN: https://quirekit.github.io/docx-bench/compare/wps-vs-kdocs/index.md · en: https://quirekit.github.io/docx-bench/en/compare/wps-vs-kdocs/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) | **95.4** | 91.4 | 100.0 | 98.5 | 91.0 | 92.9 | 83.3 | 12.1.29182 |
| 2 | [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) | **82.2** | 85.0 | 67.1 | 97.7 | 87.5 | 78.6 | 83.3 | 2026-12 |

The table lists only the 58 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, WPS Office (desktop) leads by 152 weight points and WPS Office (web) by 23. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | WPS Office (desktop) | WPS Office (web) | WPS Office (desktop) | WPS Office (web) | WPS Office (desktop) | WPS Office (web) |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | Correct | Wrong | Editable (by convention) | Partial | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | same |  | Editable (by convention) | Damaged | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | same |  | same |  | Preserved | Partial |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) | Common | Deviation | Correct | Editable (by convention) | Unavailable | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Deviation | Correct | Editable (by convention) | Damaged | same |  |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Deviation | Correct | Editable (by convention) | Damaged | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |

## Screenshots, probe by probe

*C01-03 Underline type: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C01/p04.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C01/p03.webp)

*C01-05 Superscript and subscript, raised and lowered position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C01/p06.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C01/p05.webp)

*C01-05 Superscript and subscript, raised and lowered position: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C01/p07.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C01/p08.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C01/p07.webp)

*C01-07 Highlight and character shading: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-07-after.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C01/p10.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C01/p09.webp)

*C01-09 Emphasis mark: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-09-after.webp)

*C01-12 Text effects: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C01/p13.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C01/p12.webp)

*C02-05 Tab stops: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C02/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C02/p05.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C02/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C02/p06.webp)

*C02-06 Paragraph borders and shading: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-06-after.webp)

*C02-07 Pagination control: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C02/p07.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C02/p07.webp)

*C02-07 Pagination control: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-07-after.webp)

*C02-10 Outline level: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C02/p14.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C02/p14.webp)

*C03-03 Character styles and linked styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C03/p03.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C03/p04.webp)

*C03-04 Table styles and conditional formatting: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C03/p04.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C03/p05.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C03/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C03/p06.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C04/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C04/p02.webp)

*C04-02 Chinese numbering: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-02-after.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C04/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C04/p03.webp)

*C04-05 Legal-style numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C04/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C04/p06.webp)

*C04-05 Legal-style numbering: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-05-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C04/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C04/p07.webp)

*C05-02 Margins and gutter: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C05/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C05/p04.webp)

*C05-02 Margins and gutter: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-02-after.webp)

*C05-03 Section break types: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C05/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C05/p05.webp)

*C05-03 Section break types: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-03-after.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C05/p09.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C05/p09.webp)

*C05-05 Document grid: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WPS Office (desktop) p11](https://quirekit.github.io/docx-bench/img/wps/C05/p11.webp)
- ![WPS Office (web) p11](https://quirekit.github.io/docx-bench/img/kdocs/C05/p11.webp)

*C05-05 Document grid: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-05-after.webp)

*C05-08 Page vertical alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C05/p14.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C05/p14.webp)

*C06-01 Different first page: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C06/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C06/p01.webp)

*C06-01 Different first page: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-01-after.webp)

*C06-03 Link to previous section and unlink: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C06/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C06/p05.webp)

*C06-03 Link to previous section and unlink: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C06/p07.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C06/p07.webp)

*C06-04 Page number format and restart: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WPS Office (desktop) p11](https://quirekit.github.io/docx-bench/img/wps/C06/p11.webp)
- ![WPS Office (web) p11](https://quirekit.github.io/docx-bench/img/kdocs/C06/p11.webp)

*C06-05 Page X of Y: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-05-after.webp)

*C06-06 Pictures, tables and floating objects in headers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C06/p13.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C06/p13.webp)

*C06-06 Pictures, tables and floating objects in headers: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-06-after.webp)

*C07-05 Diagonal header: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C07/p09.webp)
- ![WPS Office (web) p08](https://quirekit.github.io/docx-bench/img/kdocs/C07/p08.webp)

*C07-05 Diagonal header: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-05-after.webp)

*C07-06 Cell margins, vertical alignment and text direction: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C07/p10.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C07/p09.webp)

*C07-06 Cell margins, vertical alignment and text direction: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-06-after.webp)

*C07-07 Fixed column width and autofit to contents.: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WPS Office (desktop) p11](https://quirekit.github.io/docx-bench/img/wps/C07/p11.webp)
- ![WPS Office (web) p10](https://quirekit.github.io/docx-bench/img/kdocs/C07/p10.webp)

*C07-07 Fixed column width and autofit to contents.: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-07-after.webp)

*C07-10 Table alignment and indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C07/p14.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C07/p13.webp)

*C07-10 Table alignment and indent: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-10-after.webp)

*C07-11 Irregular table: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WPS Office (desktop) p15](https://quirekit.github.io/docx-bench/img/wps/C07/p15.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C07/p14.webp)

*C07-11 Irregular table: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-11-after.webp)

*C08-01 In-line pictures: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C08/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C08/p01.webp)

*C08-01 In-line pictures: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-01-after.webp)

*C08-03 Positioning base: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C08/p04.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C08/p03.webp)

*C08-08 Text box and linked text boxes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C08/p10.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C08/p09.webp)

*C09-01 Column chart and bar chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C09/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C09/p01.webp)

*C09-01 Column chart and bar chart: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C09/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C09/p02.webp)

*C09-02 Line chart and combo chart: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C09/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C09/p03.webp)

*C09-03 Pie and doughnut charts: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-03-after.webp)

*C10-01 Table of contents: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C10/p01.webp)

*C10-01 Table of contents: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-01-after.webp)

*C10-02 Caption: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C10/p02.webp)

*C10-02 Caption: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C10/p03.webp)

*C10-03 Cross-reference: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-03-after.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C11/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C11/p03.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p03.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p03.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C11/p07.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C11/p05.webp)

*C11-03 Endnote position: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-03-after.webp)

*C11-04 Footnote separator and continuation separator: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C11/p08.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C11/p06.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p07.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p07.webp)

*C12-05 Comments, replies and resolved: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C12/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C12/p05.webp)

*C12-06 Multiple authors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C12/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C12/p06.webp)

*C13-01 Inline equation: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C13/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C13/p01.webp)

*C13-02 Display equations and equation numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C13/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C13/p02.webp)

*C13-03 Fraction, radical, superscript/subscript: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C13/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C13/p03.webp)

*C13-03 Fraction, radical, superscript/subscript: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-03-after.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C13/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C13/p04.webp)

*C13-04 Matrix and piecewise function: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-04-after.webp)

*C13-05 Integral, summation and limit: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C13/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C13/p05.webp)

*C13-05 Integral, summation and limit: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-05-after.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C14/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![WPS Office (web) after editing](https://quirekit.github.io/docx-bench/img/kdocs/C14/edit/C14-01-after.webp)

*C14-03 Horizontal in vertical: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C14/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C14/p03.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C14/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C14/p06.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C15/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C15/p01.webp)

*C15-03 Legacy form fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C15/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C15/p03.webp)

*C17-02 Compatibility mode: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C17/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C17/p02.webp)

*C17-04 Theme: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C17/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C17/p04.webp)

[All deductions of WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md)[All deductions of WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
