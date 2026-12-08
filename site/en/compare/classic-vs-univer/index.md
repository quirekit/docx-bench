# QuireKit Classic vs Univer: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/classic-vs-univer/ · zh-CN: https://quirekit.github.io/docx-bench/compare/classic-vs-univer/index.md · en: https://quirekit.github.io/docx-bench/en/compare/classic-vs-univer/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) | **84.6** | 83.8 | 76.0 | 99.7 | 88.7 | 72.1 | 66.7 | main 0402ffd43f |
| 2 | [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) | **53.0** | 53.7 | 38.4 | 73.1 | 57.1 | 46.5 | 16.7 | 1.6.3 |

The table lists only the 90 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, QuireKit Classic leads by 367 weight points and Univer by 25. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | QuireKit Classic | Univer | QuireKit Classic | Univer | QuireKit Classic | Univer |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md) | Common | Correct | Wrong | Editable | Preserved only | Preserved | Partial |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md) | Ordinary | same |  | Editable | Partial | same |  |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | Correct | Wrong | same |  | Preserved | Partial |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Lost |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | same |  | Partial | Unavailable | Preserved | Lost |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) | Ordinary | Deviation | Missing | same |  | Preserved | Lost |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Correct | Wrong | Editable | Unavailable | Preserved | Partial |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | Correct | Wrong | Partial | Preserved only | Preserved | Partial |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Correct | Wrong | Editable | Preserved only | same |  |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) | Ordinary | Deviation | Wrong | same |  | Preserved | Partial |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | Correct | Wrong | Partial | Unavailable | Preserved | Partial |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | Correct | Deviation | Editable | Preserved only | same |  |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md) | Common | Correct | Deviation | Editable | Preserved only | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | Correct | Wrong | same |  | Preserved | Partial |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | Deviation | Wrong | Editable | Preserved only | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | same |  | Editable | Damaged | same |  |
| [C04-04 Continue numbering and restart](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md) | Common | same |  | Editable | Partial | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | Correct | Wrong | Editable | Unavailable | same |  |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) | Ordinary | Correct | Missing | same |  | Preserved | Lost |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md) | Ordinary | Correct | Missing | same |  | Preserved | Lost |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | Correct | Wrong | Partial | Unavailable | Preserved | Partial |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Editable | Partial | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-04 Nested tables](https://quirekit.github.io/docx-bench/en/probes/C07-04/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) | Common | Correct | Missing | Partial | Unavailable | Preserved | Lost |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | Correct | Deviation | Editable | Preserved only | same |  |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | same |  | same |  | Preserved | Partial |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md) | Ordinary | Deviation | Wrong | same |  | Preserved | Partial |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | same |  | Editable | Partial | Preserved | Partial |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Partial |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | Correct | Wrong | Editable | Partial | Preserved | Partial |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Correct | Deviation | same |  | Preserved | Partial |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | same |  | same |  | Preserved | Lost |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | Correct | Deviation | Preserved only | Partial | Preserved | Partial |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | same |  | Partial | Editable | Preserved | Partial |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) | Ordinary | Correct | Deviation | same |  | Preserved | Partial |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | Correct | Wrong | Editable | Unavailable | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) | Common | Correct | Missing | Editable | Unavailable | Preserved | Lost |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | same |  | Editable | Unavailable | Preserved | Lost |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) | Ordinary | Deviation | Missing | same |  | Partial | Lost |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md) | Ordinary | Correct | Wrong | same |  | Preserved | Lost |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md) | Common | same |  | Editable | Unavailable | Preserved | Lost |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | Deviation | Missing | Partial | Unavailable | Preserved | Lost |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | same |  | same |  | Preserved | Partial |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Correct | Wrong | same |  | Preserved | Lost |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Correct | Wrong | Editable | Unavailable | Preserved | Lost |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) | Common | same |  | Partial | Unavailable | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | Correct | Wrong | Partial | Unavailable | Preserved | Lost |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | same |  | same |  | Preserved | Partial |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | same |  | same |  | Preserved | Lost |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | same |  | same |  | Preserved | Partial |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md) | Ordinary | Correct | Deviation | same |  | Preserved | Partial |
| [C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md) | Rare | Correct | Wrong | same |  | same |  |
| [C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C17-03 Document properties and custom properties](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md) | Ordinary | Correct | Deviation | same |  | Preserved | Partial |

## Screenshots, probe by probe

*C01-03 Underline type: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C01/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C01/p03.webp)

*C01-03 Underline type: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-03-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p03.webp)

*C01-04 Strikethrough and double strikethrough: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C01/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C01/p04.webp)

*C01-04 Strikethrough and double strikethrough: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-04-after.webp)

*C01-05 Superscript and subscript, raised and lowered position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C01/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C01/p05.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p05.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C01/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C01/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C01/p07.webp)

*C01-07 Highlight and character shading: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-07-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-07-after.webp)

*C01-08 Character border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C01/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C01/p08.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p08.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C01/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C01/p09.webp)

*C01-09 Emphasis mark: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-09-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p09.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p09.webp)

*C01-12 Text effects: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C01/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C01/p12.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p12.webp)

*C02-01 Alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C02/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C02/p01.webp)

*C02-01 Alignment: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-01-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p01.webp)

*C02-02 Indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C02/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C02/p02.webp)

*C02-02 Indent: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-02-after.webp)

*C02-04 Spacing before and after: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C02/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C02/p04.webp)

*C02-05 Tab stops: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C02/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C02/p05.webp)

*C02-05 Tab stops: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p05.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C02/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C02/p06.webp)

*C02-06 Paragraph borders and shading: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-06-after.webp)

*C02-07 Pagination control: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C02/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C02/p07.webp)

*C02-07 Pagination control: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-07-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-07-after.webp)

*C02-08 Drop cap and in margin: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C02/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C02/p12.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p12.webp)

*C02-09 Asian typography: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C02/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C02/p13.webp)

*C02-09 Asian typography: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-09-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p13.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p13.webp)

*C02-10 Outline level: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C02/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C02/p14.webp)

*C02-10 Outline level: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-10-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-10-after.webp)

*C03-01 Style inheritance chain: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C03/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C03/p01.webp)

*C03-01 Style inheritance chain: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-01-after.webp)

*C03-02 Document defaults and the Normal style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C03/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C03/p02.webp)

*C03-02 Document defaults and the Normal style: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-02-after.webp)

*C03-03 Character styles and linked styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C03/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C03/p03.webp)

*C03-04 Table styles and conditional formatting: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C03/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C03/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p04.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C03/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C03/p05.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p05.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C04/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C04/p02.webp)

*C04-02 Chinese numbering: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-02-after.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C04/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C04/p03.webp)

*C04-03 Heading numbering linked to heading styles: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-03-after.webp)

*C04-04 Continue numbering and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C04/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C04/p04.webp)

*C04-04 Continue numbering and restart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-04-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C04/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C04/p06.webp)

*C04-06 Bullets: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-06-after.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C05/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C05/p09.webp)

*C05-04 Columns: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-04-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p09.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p09.webp)

*C05-05 Document grid: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C05/p10.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C05/p10.webp)

*C05-05 Document grid: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-05-after.webp)

*C05-07 Line numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C05/p12.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p12.webp)

*C05-08 Page vertical alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C05/p13.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p13.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p13.webp)

*C05-09 Text watermark and picture watermark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![QuireKit Classic p15](https://quirekit.github.io/docx-bench/img/classic/C05/p15.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)

*C05-09 Text watermark and picture watermark: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-09-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p15.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p15.webp)

*C05-10 Page background color: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![QuireKit Classic p17](https://quirekit.github.io/docx-bench/img/classic/C05/p17.webp)
- ![Univer p35](https://quirekit.github.io/docx-bench/img/univer/C05/p35.webp)

*C06-01 Different first page: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C06/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C06/p01.webp)

*C06-01 Different first page: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-01-after.webp)

*C06-03 Link to previous section and unlink: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C06/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C06/p05.webp)

*C06-03 Link to previous section and unlink: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C06/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C06/p07.webp)

*C06-04 Page number format and restart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C06/p11.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C06/p11.webp)

*C06-05 Page X of Y: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-05-after.webp)

*C07-01 Horizontal and vertical merging: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C07/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C07/p01.webp)

*C07-01 Horizontal and vertical merging: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-01-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p01.webp)

*C07-02 Repeat header rows across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C07/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C07/p02.webp)

*C07-02 Repeat header rows across pages: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-02-after.webp)

*C07-04 Nested tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C07/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C07/p07.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p07.webp)

*C07-05 Diagonal header: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C07/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C07/p08.webp)

*C07-05 Diagonal header: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p08.webp)

*C07-06 Cell margins, vertical alignment and text direction: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C07/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C07/p09.webp)

*C07-06 Cell margins, vertical alignment and text direction: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-06-after.webp)

*C07-07 Fixed column width and autofit to contents.: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C07/p10.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C07/p10.webp)

*C07-07 Fixed column width and autofit to contents.: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-07-after.webp)

*C07-08 Floating tables and text wrapping: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C07/p11.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C07/p11.webp)

*C07-09 Border conflicts and cell shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C07/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C07/p12.webp)

*C07-09 Border conflicts and cell shading: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-09-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-09-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p12.webp)

*C08-01 In-line pictures: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C08/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C08/p01.webp)

*C08-01 In-line pictures: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-01-after.webp)

*C08-02 Wrapping style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C08/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C08/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p02.webp)

*C08-03 Positioning base: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C08/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C08/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p03.webp)

*C08-04 Crop, rotate and flip: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C08/p04.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C08/p05.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p04.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C08/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C08/p06.webp)

*C08-05 Preset shapes with fill and line: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p05.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C08/p06.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C08/p07.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p06.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p06.webp)

*C08-08 Text box and linked text boxes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C08/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C08/p09.webp)

*C08-08 Text box and linked text boxes: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-08-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-08-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p08.webp)

*C08-10 WordArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C08/p10.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C08/p11.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p10.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p10.webp)

*C08-11 Drawing canvas: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C08/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C08/p12.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p11.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p11.webp)

*C08-12 VML legacy shapes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C08/p12.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C08/p13.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p12.webp)

*C09-01 Column chart and bar chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C09/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C09/p01.webp)

*C09-01 Column chart and bar chart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C09/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C09/p02.webp)

*C09-02 Line chart and combo chart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-02-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p02.webp)

*C09-03 Pie and doughnut charts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C09/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C09/p03.webp)

*C09-03 Pie and doughnut charts: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-03-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p03.webp)

*C09-04 Scatter chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C09/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C09/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p04.webp)

*C10-01 Table of contents: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C10/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C10/p01.webp)

*C10-01 Table of contents: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-01-after.webp)

*C10-02 Caption: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C10/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C10/p02.webp)

*C10-02 Caption: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C10/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C10/p03.webp)

*C10-03 Cross-reference: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-03-after.webp)

*C10-04 Hyperlinks and bookmarks: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C10/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C10/p04.webp)

*C10-04 Hyperlinks and bookmarks: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-04-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-04-after.webp)

*C10-08 Index: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C10/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C10/p08.webp)

*C11-01 Footnote number format and per-page restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C11/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C11/p01.webp)

*C11-01 Footnote number format and per-page restart: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-01-after.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C11/p06.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C11/p05.webp)

*C11-03 Endnote position: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-03-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-03-after.webp)

*C12-01 Insertion and deletion tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C12/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C12/p01.webp)

*C12-01 Insertion and deletion tracked changes: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-01-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p01.webp)

*C12-02 Tracked formatting changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C12/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C12/p02.webp)

*C12-02 Tracked formatting changes: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-02-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-02-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p02.webp)

*C12-03 Moved tracked change: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C12/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C12/p03.webp)

*Round trip: QuireKit Classic's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word opening QuireKit Classic's as-opened export](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export/p03.webp)
- ![Word opening QuireKit Classic's edited export](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export-edited/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p03.webp)

*C12-04 Table row insert and delete tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C12/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C12/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p04.webp)

*C12-05 Comments, replies and resolved: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C12/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C12/p05.webp)

*C12-05 Comments, replies and resolved: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p05.webp)

*C12-06 Multiple authors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C12/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C12/p06.webp)

*C12-06 Multiple authors: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-06-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p06.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p06.webp)

*C13-01 Inline equation: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C13/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C13/p01.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p01.webp)

*C13-02 Display equations and equation numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C13/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C13/p02.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C13/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C13/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p04.webp)

*C13-05 Integral, summation and limit: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C13/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C13/p05.webp)

*C13-05 Integral, summation and limit: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-05-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-05-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p05.webp)

*C13-06 Legacy equation object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C13/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C13/p06.webp)

*C13-06 Legacy equation object: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C14/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C14/edit/C14-01-after.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p01.webp)

*C14-02 Enclosed characters: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C14/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C14/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p02.webp)

*C14-03 Horizontal in vertical: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C14/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C14/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p03.webp)

*C14-04 Combine characters (two lines in one): display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C14/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C14/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p04.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C14/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C14/p06.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p03.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C15/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C15/p01.webp)

*C15-01 Content controls: after editing*

- ![QuireKit Classic after editing](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-after.webp)
- ![Univer after editing](https://quirekit.github.io/docx-bench/img/univer/C15/edit/C15-01-after.webp)

*C15-02 Repeating section content control: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C15/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C15/p02.webp)

*C15-03 Legacy form fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C15/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C15/p03.webp)

*C16-01 Right-to-left paragraphs and tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C16/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C16/p01.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p01.webp)

*C16-02 Mixed CJK, Latin and Arabic text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C16/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C16/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p02.webp)

*C16-03 Complex scripts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C16/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C16/p03.webp)

*C17-01 Restrict editing and read-only recommended: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C17/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C17/p01.webp)

*C17-02 Compatibility mode: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C17/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C17/p02.webp)

*C17-03 Document properties and custom properties: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C17/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C17/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C17/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C17/reopen/export-edited/p03.webp)

[All deductions of QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md)[All deductions of Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
