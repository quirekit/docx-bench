# WPS Office (desktop) vs QuireKit Classic: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/wps-vs-classic/ · zh-CN: https://quirekit.github.io/docx-bench/compare/wps-vs-classic/index.md · en: https://quirekit.github.io/docx-bench/en/compare/wps-vs-classic/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) | **95.4** | 91.4 | 100.0 | 98.5 | 91.0 | 92.9 | 83.3 | 12.1.29182 |
| 2 | [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) | **84.9** | 84.3 | 76.0 | 99.7 | 88.7 | 73.8 | 66.7 | main 0402ffd43f |

The table lists only the 74 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, WPS Office (desktop) leads by 194 weight points and QuireKit Classic by 43. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | WPS Office (desktop) | QuireKit Classic | WPS Office (desktop) | QuireKit Classic | WPS Office (desktop) | QuireKit Classic |
| [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | same |  | Editable (by convention) | Preserved only | same |  |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | Correct | Wrong | Editable (by convention) | Partial | same |  |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C01-13 Theme fonts and theme colors](https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md) | Ordinary | same |  | Editable (by convention) | Partial | same |  |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | Deviation | Correct | Editable (by convention) | Partial | same |  |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | same |  | same |  | Partial | Preserved |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md) | Ordinary | same |  | Editable (by convention) | Partial | same |  |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md) | Ordinary | Correct | Wrong | Editable (by convention) | Unavailable | same |  |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md) | Ordinary | Correct | Deviation | Editable (by convention) | Damaged | same |  |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | same |  | Editable (by convention) | Partial | same |  |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | same |  | Editable (by convention) | Preserved only | same |  |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md) | Ordinary | same |  | Editable (by convention) | Preserved only | same |  |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | Deviation | Wrong | Editable (by convention) | Partial | same |  |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | same |  | Editable (by convention) | Preserved only | same |  |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | Correct | Missing | Editable (by convention) | Partial | same |  |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | Correct | Deviation | Editable (by convention) | Partial | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | same |  | Editable (by convention) | Preserved only | same |  |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) | Ordinary | Deviation | Correct | Editable (by convention) | Preserved only | same |  |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md) | Ordinary | same |  | Editable (by convention) | Preserved only | same |  |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Correct | Wrong | Editable (by convention) | Preserved only | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) | Ordinary | same |  | Editable (by convention) | Unavailable | Preserved | Partial |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md) | Ordinary | Deviation | Correct | Editable (by convention) | Partial | same |  |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md) | Common | same |  | same |  | Partial | Preserved |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | Correct | Deviation | Editable (by convention) | Partial | Partial | Preserved |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Deviation | Correct | Editable (by convention) | Partial | same |  |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | same |  | Editable (by convention) | Partial | same |  |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | Correct | Missing | Editable (by convention) | Unavailable | same |  |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) | Ordinary | Correct | Missing | Editable (by convention) | Unavailable | same |  |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md) | Ordinary | Correct | Missing | Editable (by convention) | Unavailable | same |  |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md) | Ordinary | Correct | Missing | Editable (by convention) | Unavailable | same |  |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Deviation | Missing | Editable (by convention) | Unavailable | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | Correct | Deviation | Editable (by convention) | Partial | same |  |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md) | Ordinary | same |  | Editable (by convention) | Partial | same |  |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | same |  | Editable (by convention) | Preserved only | same |  |
| [C15-04 Embedded Excel object](https://quirekit.github.io/docx-bench/en/probes/C15-04/index.md) | Ordinary | same |  | Editable (by convention) | Partial | same |  |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | Correct | Wrong | same |  | same |  |
| [C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md) | Rare | Deviation | Correct | same |  | same |  |

## Screenshots, probe by probe

*C01-01 Separate East Asian and Latin fonts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C01/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C01/p01.webp)

*C01-01 Separate East Asian and Latin fonts: after editing*

- ![WPS Office (desktop) after editing](https://quirekit.github.io/docx-bench/img/wps/C01/edit/C01-01-after.webp)
- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-after.webp)

*C01-05 Superscript and subscript, raised and lowered position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C01/p06.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C01/p05.webp)

*C01-05 Superscript and subscript, raised and lowered position: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C01/p07.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C01/p08.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C01/p07.webp)

*C01-08 Character border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C01/p09.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C01/p08.webp)

*C01-08 Character border: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-08-after.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C01/p10.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C01/p09.webp)

*C01-09 Emphasis mark: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-after.webp)

*C01-12 Text effects: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C01/p13.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C01/p12.webp)

*C01-13 Theme fonts and theme colors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C01/p14.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C01/p13.webp)

*C01-13 Theme fonts and theme colors: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-13-after.webp)

*C02-01 Alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C02/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C02/p01.webp)

*C02-02 Indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C02/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C02/p02.webp)

*C02-02 Indent: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-02-after.webp)

*C02-05 Tab stops: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C02/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C02/p05.webp)

*C02-05 Tab stops: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-after.webp)

*C02-08 Drop cap and in margin: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WPS Office (desktop) p12](https://quirekit.github.io/docx-bench/img/wps/C02/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C02/p12.webp)

*C02-09 Asian typography: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C02/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C02/p13.webp)

*C02-09 Asian typography: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-after.webp)

*C03-02 Document defaults and the Normal style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C03/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C03/p02.webp)

*C03-02 Document defaults and the Normal style: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-after.webp)

*C03-04 Table styles and conditional formatting: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C03/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C03/p04.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C03/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C03/p05.webp)

*C03-05 Direct formatting overriding styles: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-after.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C04/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C04/p02.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C04/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C04/p03.webp)

*C04-05 Legal-style numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C04/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C04/p05.webp)

*C04-05 Legal-style numbering: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C04/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C04/p06.webp)

*Round trip: WPS Office (desktop)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WPS Office (desktop)'s as-opened export](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export/p06.webp)
- ![Word opening WPS Office (desktop)'s edited export](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export-edited/p06.webp)

*C04-07 Tab and space after the number: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C04/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C04/p07.webp)

*C04-07 Tab and space after the number: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-07-after.webp)

*C05-02 Margins and gutter: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C05/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C05/p04.webp)

*C05-02 Margins and gutter: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-after.webp)

*C05-03 Section break types: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C05/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C05/p05.webp)

*C05-03 Section break types: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-after.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C05/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C05/p09.webp)

*C05-09 Text watermark and picture watermark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WPS Office (desktop) p16](https://quirekit.github.io/docx-bench/img/wps/C05/p16.webp)
- ![QuireKit Classic p15](https://quirekit.github.io/docx-bench/img/classic/C05/p15.webp)

*C05-09 Text watermark and picture watermark: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C06/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C06/p07.webp)

*C06-04 Page number format and restart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WPS Office (desktop) p11](https://quirekit.github.io/docx-bench/img/wps/C06/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C06/p11.webp)

*C06-05 Page X of Y: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-after.webp)

*C06-06 Pictures, tables and floating objects in headers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C06/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C06/p13.webp)

*C06-06 Pictures, tables and floating objects in headers: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-06-after.webp)

*C06-07 Header border line and distance from the edge: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C06/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C06/p14.webp)

*C06-07 Header border line and distance from the edge: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-after.webp)

*C07-05 Diagonal header: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C07/p09.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C07/p08.webp)

*C07-05 Diagonal header: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-after.webp)

*C07-07 Fixed column width and autofit to contents.: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WPS Office (desktop) p11](https://quirekit.github.io/docx-bench/img/wps/C07/p11.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C07/p10.webp)

*C07-07 Fixed column width and autofit to contents.: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-after.webp)

*C07-08 Floating tables and text wrapping: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![WPS Office (desktop) p12](https://quirekit.github.io/docx-bench/img/wps/C07/p12.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C07/p11.webp)

*C07-08 Floating tables and text wrapping: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-08-after.webp)

*C07-10 Table alignment and indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C07/p14.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C07/p13.webp)

*C07-10 Table alignment and indent: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-after.webp)

*C07-11 Irregular table: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WPS Office (desktop) p15](https://quirekit.github.io/docx-bench/img/wps/C07/p15.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C07/p14.webp)

*C07-11 Irregular table: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-after.webp)

*C08-02 Wrapping style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C08/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C08/p02.webp)

*C08-02 Wrapping style: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-02-after.webp)

*C08-03 Positioning base: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C08/p04.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C08/p03.webp)

*C08-03 Positioning base: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-03-after.webp)

*C08-04 Crop, rotate and flip: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C08/p06.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C08/p04.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C08/p07.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C08/p05.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C08/p08.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C08/p06.webp)

*C08-06 Freeform curve and arrow: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-06-after.webp)

*C08-07 Group object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C08/p09.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C08/p07.webp)

*C08-07 Group object: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-07-after.webp)

*C08-09 SmartArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![WPS Office (desktop) p11](https://quirekit.github.io/docx-bench/img/wps/C08/p11.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C08/p09.webp)

*C08-09 SmartArt: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-09-after.webp)

*C08-10 WordArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WPS Office (desktop) p12](https://quirekit.github.io/docx-bench/img/wps/C08/p12.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C08/p10.webp)

*C08-10 WordArt: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-10-after.webp)

*C08-11 Drawing canvas: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C08/p13.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C08/p11.webp)

*C08-11 Drawing canvas: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-11-after.webp)

*C08-12 VML legacy shapes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C08/p14.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C08/p12.webp)

*C08-12 VML legacy shapes: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-after.webp)

*C09-01 Column chart and bar chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C09/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C09/p01.webp)

*C09-01 Column chart and bar chart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C09/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C09/p02.webp)

*C09-02 Line chart and combo chart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C09/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C09/p03.webp)

*C09-03 Pie and doughnut charts: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-after.webp)

*C09-04 Scatter chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C09/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C09/p04.webp)

*C09-04 Scatter chart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-04-after.webp)

*C10-07 Mail merge field: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C10/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C10/p07.webp)

*C10-07 Mail merge field: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-07-after.webp)

*C10-08 Index: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C10/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C10/p08.webp)

*C10-08 Index: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-08-after.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C11/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C11/p03.webp)

*C11-04 Footnote separator and continuation separator: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C11/p08.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C11/p07.webp)

*C12-01 Insertion and deletion tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C12/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C12/p01.webp)

*C12-02 Tracked formatting changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C12/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C12/p02.webp)

*C12-03 Moved tracked change: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C12/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C12/p03.webp)

*C12-03 Moved tracked change: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-03-after.webp)

*Round trip: QuireKit Classic's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word opening QuireKit Classic's as-opened export](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export/p03.webp)
- ![Word opening QuireKit Classic's edited export](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export-edited/p03.webp)

*C12-04 Table row insert and delete tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C12/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C12/p04.webp)

*C12-04 Table row insert and delete tracked changes: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-04-after.webp)

*C12-05 Comments, replies and resolved: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C12/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C12/p05.webp)

*Round trip: WPS Office (desktop)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening WPS Office (desktop)'s as-opened export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p05.webp)
- ![Word opening WPS Office (desktop)'s edited export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p05.webp)

*C12-06 Multiple authors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C12/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C12/p06.webp)

*C12-06 Multiple authors: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-after.webp)

*Round trip: WPS Office (desktop)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening WPS Office (desktop)'s as-opened export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p06.webp)
- ![Word opening WPS Office (desktop)'s edited export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p06.webp)

*C13-02 Display equations and equation numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C13/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C13/p02.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C13/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C13/p04.webp)

*C13-04 Matrix and piecewise function: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-after.webp)

*C13-05 Integral, summation and limit: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C13/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C13/p05.webp)

*C13-06 Legacy equation object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C13/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C13/p06.webp)

*C13-06 Legacy equation object: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C14/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-after.webp)

*C14-02 Enclosed characters: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C14/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C14/p02.webp)

*C14-02 Enclosed characters: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-02-after.webp)

*C14-03 Horizontal in vertical: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C14/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C14/p03.webp)

*C14-03 Horizontal in vertical: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-03-after.webp)

*C14-04 Combine characters (two lines in one): display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C14/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C14/p04.webp)

*C14-04 Combine characters (two lines in one): after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-04-after.webp)

*C14-05 Combine characters (merged characters): display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C14/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C14/p05.webp)

*C14-05 Combine characters (merged characters): after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-05-after.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C14/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C14/p06.webp)

*C14-06 Vertical text: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-06-after.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C15/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C15/p01.webp)

*C15-01 Content controls: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-after.webp)

*C15-02 Repeating section content control: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C15/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C15/p02.webp)

*C15-02 Repeating section content control: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-02-after.webp)

*C15-03 Legacy form fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C15/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C15/p03.webp)

*C15-03 Legacy form fields: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-03-after.webp)

*C15-04 Embedded Excel object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C15/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C15/p04.webp)

*C15-04 Embedded Excel object: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-04-after.webp)

*C16-01 Right-to-left paragraphs and tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C16/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C16/p01.webp)

*C16-03 Complex scripts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C16/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C16/p03.webp)

[All deductions of WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md)[All deductions of QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
