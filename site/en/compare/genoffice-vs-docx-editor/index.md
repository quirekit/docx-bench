# GenOffice vs docx-editor: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/genoffice-vs-docx-editor/ · zh-CN: https://quirekit.github.io/docx-bench/compare/genoffice-vs-docx-editor/index.md · en: https://quirekit.github.io/docx-bench/en/compare/genoffice-vs-docx-editor/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) | **76.9** | 68.7 | 75.3 | 100.0 | 71.5 | 61.6 | 66.7 | 0.14.96 |
| 2 | [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) | **72.6** | 76.9 | 47.3 | 100.0 | 81.4 | 67.4 | 33.3 | 2.43.0 |

The table lists only the 81 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, GenOffice leads by 158 weight points and docx-editor by 120. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | GenOffice | docx-editor | GenOffice | docx-editor | GenOffice | docx-editor |
| [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-02 Font size and Chinese size names](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md) | Common | Correct | Deviation | Editable | Preserved only | same |  |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md) | Ordinary | same |  | Editable | Partial | same |  |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | Wrong | Correct | Editable | Preserved only | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | Correct | Missing | Editable | Unavailable | same |  |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) | Ordinary | Deviation | Missing | same |  | same |  |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Deviation | Correct | Editable | Partial | same |  |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | Wrong | Correct | same |  | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Wrong | Correct | Editable | Preserved only | same |  |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | Deviation | Correct | Editable | Preserved only | same |  |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Wrong | Deviation | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | same |  | Editable | Partial | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C04-04 Continue numbering and restart](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Wrong | Correct | Editable | Preserved only | same |  |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | Correct | Deviation | Editable | Preserved only | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | Missing | Correct | same |  | same |  |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | same |  | Partial | Damaged | same |  |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Partial | Editable | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | Deviation | Correct | Editable | Preserved only | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) | Common | same |  | Partial | Editable | same |  |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Partial | Editable | same |  |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | Correct | Deviation | Editable | Preserved only | same |  |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | Wrong | Correct | same |  | same |  |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Wrong | Deviation | same |  | same |  |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | Wrong | Deviation | Preserved only | Partial | same |  |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) | Common | same |  | Partial | Editable | same |  |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | Wrong | Correct | Partial | Editable | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | Wrong | Correct | same |  | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Deviation | Wrong | Editable | Preserved only | same |  |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | Correct | Missing | Editable | Unavailable | same |  |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | Deviation | Missing | same |  | same |  |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) | Ordinary | Deviation | Missing | same |  | same |  |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Missing | Correct | same |  | same |  |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | Correct | Wrong | same |  | same |  |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |

## Screenshots, probe by probe

*C01-01 Separate East Asian and Latin fonts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C01/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p01.webp)

*C01-01 Separate East Asian and Latin fonts: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-01-after.webp)

*C01-02 Font size and Chinese size names: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C01/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p02.webp)

*C01-02 Font size and Chinese size names: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-02-after.webp)

*C01-03 Underline type: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C01/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p03.webp)

*C01-03 Underline type: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-after.webp)

*C01-04 Strikethrough and double strikethrough: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C01/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p04.webp)

*C01-04 Strikethrough and double strikethrough: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-04-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-04-after.webp)

*C01-05 Superscript and subscript, raised and lowered position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C01/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p05.webp)

*C01-05 Superscript and subscript, raised and lowered position: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-05-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C01/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p07.webp)

*C01-07 Highlight and character shading: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-07-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-07-after.webp)

*C01-08 Character border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C01/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p08.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C01/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p09.webp)

*C01-09 Emphasis mark: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-09-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-09-after.webp)

*C01-12 Text effects: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C01/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p12.webp)

*C02-01 Alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C02/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p01.webp)

*C02-01 Alignment: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-after.webp)

*C02-02 Indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C02/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p02.webp)

*C02-02 Indent: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-02-after.webp)

*C02-05 Tab stops: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C02/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p05.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C02/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p06.webp)

*C02-06 Paragraph borders and shading: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-06-after.webp)

*C02-09 Asian typography: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C02/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p13.webp)

*C02-09 Asian typography: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-09-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-after.webp)

*C02-10 Outline level: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C02/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p14.webp)

*C02-10 Outline level: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-10-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-after.webp)

*C03-01 Style inheritance chain: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C03/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p01.webp)

*C03-01 Style inheritance chain: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-after.webp)

*C03-02 Document defaults and the Normal style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C03/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p02.webp)

*C03-02 Document defaults and the Normal style: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-after.webp)

*C03-03 Character styles and linked styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C03/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p03.webp)

*C03-04 Table styles and conditional formatting: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C03/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p04.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C03/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p05.webp)

*C03-05 Direct formatting overriding styles: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-05-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-05-after.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C04/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p02.webp)

*C04-02 Chinese numbering: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-after.webp)

*C04-04 Continue numbering and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C04/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p04.webp)

*C04-04 Continue numbering and restart: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-04-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-04-after.webp)

*C04-05 Legal-style numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C04/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p05.webp)

*C04-05 Legal-style numbering: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p06.webp)

*C04-06 Bullets: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-after.webp)

*C05-03 Section break types: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C05/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p05.webp)

*C05-03 Section break types: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-after.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p09.webp)

*C05-04 Columns: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-04-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-after.webp)

*C05-05 Document grid: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C05/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p10.webp)

*C05-05 Document grid: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-05-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-after.webp)

*C05-06 Page border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C05/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p11.webp)

*C05-09 Text watermark and picture watermark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![GenOffice p15](https://quirekit.github.io/docx-bench/img/genoffice/C05/p15.webp)
- ![docx-editor p15](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p15.webp)

*C05-09 Text watermark and picture watermark: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-09-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-after.webp)

*C05-10 Page background color: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C05/p01.webp)
- ![docx-editor p17](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p17.webp)

*C06-01 Different first page: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p01.webp)

*C06-01 Different first page: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-01-after.webp)

*C06-02 Different odd and even: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p03.webp)

*C06-02 Different odd and even: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-02-after.webp)

*C06-03 Link to previous section and unlink: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C06/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p05.webp)

*C06-03 Link to previous section and unlink: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p07.webp)

*C06-04 Page number format and restart: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-04-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p11.webp)

*C06-06 Pictures, tables and floating objects in headers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C06/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p13.webp)

*C06-06 Pictures, tables and floating objects in headers: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-06-after.webp)

*C06-07 Header border line and distance from the edge: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p14.webp)

*C07-01 Horizontal and vertical merging: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C07/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p01.webp)

*C07-01 Horizontal and vertical merging: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-01-after.webp)

*C07-02 Repeat header rows across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C07/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p02.webp)

*C07-02 Repeat header rows across pages: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-after.webp)

*C07-03 Rows breaking across pages and not breaking: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C07/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p04.webp)

*C07-06 Cell margins, vertical alignment and text direction: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C07/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p09.webp)

*C07-06 Cell margins, vertical alignment and text direction: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-after.webp)

*C07-07 Fixed column width and autofit to contents.: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C07/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p10.webp)

*C07-07 Fixed column width and autofit to contents.: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-07-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-07-after.webp)

*C07-09 Border conflicts and cell shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p12.webp)

*C07-09 Border conflicts and cell shading: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-09-after.webp)

*C07-10 Table alignment and indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C07/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p13.webp)

*C07-10 Table alignment and indent: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-after.webp)

*C07-11 Irregular table: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C07/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p14.webp)

*C07-11 Irregular table: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-after.webp)

*C08-01 In-line pictures: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C08/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p01.webp)

*C08-01 In-line pictures: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-01-after.webp)

*C08-02 Wrapping style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C08/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p02.webp)

*C08-02 Wrapping style: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-02-after.webp)

*C08-03 Positioning base: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C08/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p03.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p05.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p06.webp)

*C08-07 Group object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C08/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p07.webp)

*C08-12 VML legacy shapes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C08/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p12.webp)

*C08-12 VML legacy shapes: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-after.webp)

*C09-01 Column chart and bar chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C09/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p01.webp)

*C09-01 Column chart and bar chart: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C09/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p02.webp)

*C09-02 Line chart and combo chart: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C09/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p03.webp)

*C09-03 Pie and doughnut charts: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-after.webp)

*C09-04 Scatter chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C09/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p04.webp)

*C10-01 Table of contents: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C10/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p01.webp)

*C10-01 Table of contents: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-01-after.webp)

*C10-02 Caption: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C10/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p02.webp)

*C10-02 Caption: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C10/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p03.webp)

*C10-03 Cross-reference: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-after.webp)

*C10-04 Hyperlinks and bookmarks: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C10/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p04.webp)

*C10-04 Hyperlinks and bookmarks: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-04-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-04-after.webp)

*C10-08 Index: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C10/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p08.webp)

*C11-01 Footnote number format and per-page restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C11/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p01.webp)

*C11-01 Footnote number format and per-page restart: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-01-after.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p03.webp)

*C11-02 Long footnote continued across pages: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-02-after.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p06.webp)

*C11-04 Footnote separator and continuation separator: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C11/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p07.webp)

*C12-01 Insertion and deletion tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C12/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p01.webp)

*C12-01 Insertion and deletion tracked changes: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-after.webp)

*C12-02 Tracked formatting changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C12/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p02.webp)

*C13-01 Inline equation: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p01.webp)

*C13-01 Inline equation: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-after.webp)

*C13-02 Display equations and equation numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C13/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p02.webp)

*C13-02 Display equations and equation numbers: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-after.webp)

*C13-03 Fraction, radical, superscript/subscript: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C13/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p03.webp)

*C13-03 Fraction, radical, superscript/subscript: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-after.webp)

*C13-05 Integral, summation and limit: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C13/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p05.webp)

*C13-05 Integral, summation and limit: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-05-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-after.webp)

*C13-06 Legacy equation object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C13/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p06.webp)

*C13-06 Legacy equation object: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C14/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C14/edit/C14-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-after.webp)

*C14-02 Enclosed characters: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C14/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p02.webp)

*C14-03 Horizontal in vertical: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C14/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p03.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C14/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p06.webp)

*C15-03 Legacy form fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C15/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p03.webp)

*C16-01 Right-to-left paragraphs and tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C16/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p01.webp)

*C16-02 Mixed CJK, Latin and Arabic text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C16/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p02.webp)

*C17-04 Theme: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C17/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p04.webp)

[All deductions of GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md)[All deductions of docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
