# MROffice vs Univer: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-univer/ · zh-CN: https://quirekit.github.io/docx-bench/compare/mroffice-vs-univer/index.md · en: https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-univer/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) | **78.8** | 70.4 | 78.8 | 100.0 | 74.6 | 59.3 | 83.3 | 0.1.10 |
| 2 | [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) | **53.0** | 53.7 | 38.4 | 73.1 | 57.1 | 46.5 | 16.7 | 1.6.3 |

The table lists only the 101 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, MROffice leads by 350 weight points and Univer by 58. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | MROffice | Univer | MROffice | Univer | MROffice | Univer |
| [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-02 Font size and Chinese size names](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md) | Common | Correct | Wrong | Editable | Preserved only | Preserved | Partial |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md) | Ordinary | same |  | Editable | Partial | same |  |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | Correct | Wrong | Editable | Partial | Preserved | Partial |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Lost |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | Correct | Missing | Editable | Unavailable | Preserved | Lost |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) | Ordinary | Deviation | Missing | same |  | Preserved | Lost |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Correct | Wrong | Editable | Unavailable | Preserved | Partial |
| [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | same |  | Editable | Preserved only | Preserved | Partial |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Correct | Wrong | Editable | Preserved only | same |  |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) | Ordinary | Deviation | Wrong | same |  | Preserved | Partial |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | Deviation | Wrong | Editable | Unavailable | Preserved | Partial |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | Deviation | Wrong | Damaged | Partial | Preserved | Partial |
| [C04-01 Multilevel list](https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | Correct | Wrong | Editable | Preserved only | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Deviation | Correct | Editable | Damaged | same |  |
| [C04-04 Continue numbering and restart](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md) | Common | same |  | Editable | Partial | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | same |  | Editable | Partial | same |  |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | Wrong | Correct | Editable | Partial | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | Deviation | Wrong | Editable | Unavailable | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md) | Ordinary | Correct | Missing | same |  | Preserved | Lost |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | same |  | Partial | Unavailable | Preserved | Partial |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | same |  | Damaged | Partial | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Editable | Partial | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | same |  | Damaged | Partial | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | Wrong | Correct | Damaged | Partial | same |  |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-04 Nested tables](https://quirekit.github.io/docx-bench/en/probes/C07-04/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) | Common | Correct | Missing | Partial | Unavailable | Preserved | Lost |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | same |  | Editable | Partial | same |  |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | same |  | same |  | Preserved | Partial |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md) | Ordinary | Wrong | Deviation | same |  | Preserved | Partial |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | Correct | Wrong | Editable | Partial | Preserved | Partial |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Partial |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | same |  | same |  | Preserved | Partial |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Correct | Deviation | same |  | Preserved | Partial |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | Deviation | Wrong | Editable | Partial | Preserved | Lost |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | Correct | Deviation | same |  | Preserved | Partial |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | same |  | Partial | Editable | Preserved | Partial |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) | Ordinary | Correct | Deviation | same |  | Preserved | Partial |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | same |  | Partial | Unavailable | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Wrong | Correct | same |  | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | Wrong | Correct | Partial | Preserved only | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) | Common | Correct | Missing | Partial | Unavailable | same |  |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | same |  | Editable | Unavailable | same |  |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) | Ordinary | Deviation | Missing | same |  | same |  |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md) | Common | same |  | Editable | Unavailable | same |  |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | Deviation | Missing | Partial | Unavailable | same |  |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | same |  | same |  | Preserved | Partial |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) | Common | same |  | Partial | Editable | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Deviation | Wrong | Editable | Partial | Preserved | Lost |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Correct | Wrong | Editable | Unavailable | Preserved | Lost |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) | Common | same |  | Editable | Unavailable | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | Correct | Wrong | Partial | Unavailable | Preserved | Lost |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Deviation | Missing | same |  | same |  |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | Deviation | Wrong | same |  | Preserved | Partial |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md) | Ordinary | Correct | Deviation | same |  | Preserved | Partial |
| [C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md) | Rare | Correct | Wrong | same |  | same |  |
| [C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C17-03 Document properties and custom properties](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md) | Ordinary | Correct | Deviation | same |  | Preserved | Partial |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |

## Screenshots, probe by probe

*C01-01 Separate East Asian and Latin fonts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C01/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C01/p01.webp)

*C01-01 Separate East Asian and Latin fonts: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-01-after.webp)

*C01-02 Font size and Chinese size names: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C01/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C01/p02.webp)

*C01-02 Font size and Chinese size names: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-02-after.webp)

*C01-03 Underline type: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C01/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C01/p03.webp)

*C01-03 Underline type: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-03-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p03.webp)

*C01-04 Strikethrough and double strikethrough: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C01/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C01/p04.webp)

*C01-04 Strikethrough and double strikethrough: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-04-after.webp)

*C01-05 Superscript and subscript, raised and lowered position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C01/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C01/p05.webp)

*C01-05 Superscript and subscript, raised and lowered position: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p05.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C01/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C01/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C01/p07.webp)

*C01-07 Highlight and character shading: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-07-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-07-after.webp)

*C01-08 Character border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C01/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C01/p08.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p08.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C01/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C01/p09.webp)

*C01-09 Emphasis mark: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-09-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-09-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p09.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p09.webp)

*C01-12 Text effects: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C01/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C01/p12.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p12.webp)

*C02-01 Alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C02/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C02/p01.webp)

*C02-01 Alignment: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-01-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p01.webp)

*C02-04 Spacing before and after: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C02/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C02/p04.webp)

*C02-05 Tab stops: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C02/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C02/p05.webp)

*C02-05 Tab stops: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p05.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C02/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C02/p06.webp)

*C02-06 Paragraph borders and shading: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-06-after.webp)

*C02-07 Pagination control: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C02/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C02/p07.webp)

*C02-07 Pagination control: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-07-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-07-after.webp)

*C02-08 Drop cap and in margin: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C02/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C02/p12.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p12.webp)

*C02-09 Asian typography: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C02/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C02/p13.webp)

*C02-09 Asian typography: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-09-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-09-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p13.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p13.webp)

*C02-10 Outline level: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C02/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C02/p14.webp)

*C02-10 Outline level: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-10-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-10-after.webp)

*C03-01 Style inheritance chain: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C03/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C03/p01.webp)

*C03-01 Style inheritance chain: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-01-after.webp)

*C03-02 Document defaults and the Normal style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C03/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C03/p02.webp)

*C03-02 Document defaults and the Normal style: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-02-after.webp)

*C03-04 Table styles and conditional formatting: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C03/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C03/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p04.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C03/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C03/p05.webp)

*C03-05 Direct formatting overriding styles: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p05.webp)

*C04-01 Multilevel list: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C04/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C04/p01.webp)

*C04-01 Multilevel list: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-01-after.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C04/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C04/p02.webp)

*C04-02 Chinese numbering: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-02-after.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C04/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C04/p03.webp)

*C04-03 Heading numbering linked to heading styles: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-03-after.webp)

*C04-04 Continue numbering and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C04/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C04/p04.webp)

*C04-04 Continue numbering and restart: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-04-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C04/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C04/p06.webp)

*C04-06 Bullets: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-06-after.webp)

*C04-07 Tab and space after the number: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C04/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C04/p07.webp)

*C05-02 Margins and gutter: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C05/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C05/p04.webp)

*C05-02 Margins and gutter: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-02-after.webp)

*C05-03 Section break types: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C05/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C05/p05.webp)

*C05-03 Section break types: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-03-after.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C05/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C05/p09.webp)

*C05-04 Columns: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-04-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p09.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p09.webp)

*C05-05 Document grid: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C05/p09.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C05/p10.webp)

*C05-05 Document grid: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-05-after.webp)

*C05-06 Page border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C05/p10.webp)
- ![Univer p34](https://quirekit.github.io/docx-bench/img/univer/C05/p34.webp)

*C05-07 Line numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C05/p11.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p12.webp)

*C05-08 Page vertical alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C05/p12.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p13.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p13.webp)

*C05-09 Text watermark and picture watermark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C05/p14.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)

*C05-09 Text watermark and picture watermark: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-09-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-09-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p15.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p15.webp)

*C05-10 Page background color: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![MROffice p16](https://quirekit.github.io/docx-bench/img/mroffice/C05/p16.webp)
- ![Univer p35](https://quirekit.github.io/docx-bench/img/univer/C05/p35.webp)

*C06-01 Different first page: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C06/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C06/p01.webp)

*C06-01 Different first page: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-01-after.webp)

*C06-03 Link to previous section and unlink: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C06/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C06/p05.webp)

*C06-03 Link to previous section and unlink: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C06/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C06/p07.webp)

*C06-04 Page number format and restart: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C06/p11.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C06/p11.webp)

*C06-05 Page X of Y: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-05-after.webp)

*C06-07 Header border line and distance from the edge: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C06/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C06/p14.webp)

*C06-07 Header border line and distance from the edge: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-07-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-07-after.webp)

*C07-01 Horizontal and vertical merging: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C07/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C07/p01.webp)

*C07-01 Horizontal and vertical merging: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-01-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p01.webp)

*C07-02 Repeat header rows across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C07/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C07/p02.webp)

*C07-02 Repeat header rows across pages: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-02-after.webp)

*C07-04 Nested tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C07/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C07/p07.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p07.webp)

*C07-05 Diagonal header: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C07/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C07/p08.webp)

*C07-05 Diagonal header: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p08.webp)

*C07-06 Cell margins, vertical alignment and text direction: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C07/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C07/p09.webp)

*C07-06 Cell margins, vertical alignment and text direction: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-06-after.webp)

*C07-07 Fixed column width and autofit to contents.: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C07/p10.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C07/p10.webp)

*C07-07 Fixed column width and autofit to contents.: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-07-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-07-after.webp)

*C07-09 Border conflicts and cell shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C07/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C07/p12.webp)

*C07-09 Border conflicts and cell shading: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-09-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-09-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p12.webp)

*C07-10 Table alignment and indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C07/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C07/p13.webp)

*C07-10 Table alignment and indent: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-10-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-10-after.webp)

*C08-01 In-line pictures: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C08/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C08/p01.webp)

*C08-01 In-line pictures: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-01-after.webp)

*C08-02 Wrapping style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C08/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C08/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p02.webp)

*C08-03 Positioning base: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C08/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C08/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p03.webp)

*C08-04 Crop, rotate and flip: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C08/p04.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C08/p05.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p04.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C08/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C08/p06.webp)

*C08-05 Preset shapes with fill and line: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p05.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C08/p06.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C08/p07.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p06.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p06.webp)

*C08-07 Group object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C08/p07.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C08/p08.webp)

*C08-08 Text box and linked text boxes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C08/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C08/p09.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p08.webp)

*C08-10 WordArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C08/p10.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C08/p11.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p10.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p10.webp)

*C08-11 Drawing canvas: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C08/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C08/p12.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p11.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p11.webp)

*C08-12 VML legacy shapes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C08/p12.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C08/p13.webp)

*C08-12 VML legacy shapes: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-12-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-12-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p12.webp)

*C09-01 Column chart and bar chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C09/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C09/p01.webp)

*C09-02 Line chart and combo chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C09/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C09/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p02.webp)

*C09-03 Pie and doughnut charts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C09/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C09/p03.webp)

*C09-03 Pie and doughnut charts: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-03-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p03.webp)

*C09-04 Scatter chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C09/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C09/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p04.webp)

*C10-01 Table of contents: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C10/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C10/p01.webp)

*C10-01 Table of contents: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-01-after.webp)

*C10-02 Caption: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C10/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C10/p02.webp)

*C10-02 Caption: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C10/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C10/p03.webp)

*C10-03 Cross-reference: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-03-after.webp)

*C10-04 Hyperlinks and bookmarks: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C10/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C10/p04.webp)

*C10-04 Hyperlinks and bookmarks: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-04-after.webp)

*C10-05 Date and document property fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C10/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C10/p05.webp)

*C10-08 Index: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C10/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C10/p08.webp)

*C11-01 Footnote number format and per-page restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C11/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C11/p01.webp)

*C11-01 Footnote number format and per-page restart: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-01-after.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C11/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C11/p03.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C11/p06.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C11/p05.webp)

*C11-03 Endnote position: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-03-after.webp)

*C11-04 Footnote separator and continuation separator: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C11/p07.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C11/p06.webp)

*C12-01 Insertion and deletion tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C12/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C12/p01.webp)

*C12-01 Insertion and deletion tracked changes: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-01-after.webp)

*C12-02 Tracked formatting changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C12/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C12/p02.webp)

*C12-02 Tracked formatting changes: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-02-after.webp)

*C12-03 Moved tracked change: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C12/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C12/p03.webp)

*C12-04 Table row insert and delete tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C12/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C12/p04.webp)

*C12-05 Comments, replies and resolved: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C12/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C12/p05.webp)

*C12-05 Comments, replies and resolved: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-05-after.webp)

*C12-06 Multiple authors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C12/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C12/p06.webp)

*C12-06 Multiple authors: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-06-after.webp)

*C13-01 Inline equation: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C13/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C13/p01.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p01.webp)

*C13-02 Display equations and equation numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C13/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C13/p02.webp)

*C13-03 Fraction, radical, superscript/subscript: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C13/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C13/p03.webp)

*C13-03 Fraction, radical, superscript/subscript: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-03-after.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C13/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C13/p04.webp)

*C13-04 Matrix and piecewise function: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-04-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p04.webp)

*C13-05 Integral, summation and limit: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C13/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C13/p05.webp)

*C13-05 Integral, summation and limit: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p05.webp)

*C13-06 Legacy equation object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C13/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C13/p06.webp)

*C13-06 Legacy equation object: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C14/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C14/edit/C14-01-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p01.webp)

*C14-02 Enclosed characters: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C14/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C14/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p02.webp)

*C14-03 Horizontal in vertical: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C14/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C14/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p03.webp)

*C14-04 Combine characters (two lines in one): display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C14/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C14/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p04.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C14/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C14/p06.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p03.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C15/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C15/p01.webp)

*C15-01 Content controls: after editing*

- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C15/edit/C15-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C15/edit/C15-01-after.webp)

*C15-03 Legacy form fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C15/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C15/p03.webp)

*C16-01 Right-to-left paragraphs and tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C16/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C16/p01.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p01.webp)

*C16-02 Mixed CJK, Latin and Arabic text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C16/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C16/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p02.webp)

*C16-03 Complex scripts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C16/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C16/p03.webp)

*C17-01 Restrict editing and read-only recommended: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C17/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C17/p01.webp)

*C17-02 Compatibility mode: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C17/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C17/p02.webp)

*C17-03 Document properties and custom properties: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C17/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C17/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C17/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C17/reopen/export-edited/p03.webp)

*C17-04 Theme: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C17/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C17/p04.webp)

[All deductions of MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md)[All deductions of Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
