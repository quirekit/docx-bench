# WordCraft vs docx-editor: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-docx-editor/ · zh-CN: https://quirekit.github.io/docx-bench/compare/wordcraft-vs-docx-editor/index.md · en: https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-docx-editor/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) | **77.6** | 71.3 | 77.4 | 93.8 | 74.3 | 64.0 | 66.7 | 0.20.1 |
| 2 | [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) | **72.6** | 76.9 | 47.3 | 100.0 | 81.4 | 67.4 | 33.3 | 2.43.0 |

The table lists only the 79 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, WordCraft leads by 163 weight points and docx-editor by 132. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | WordCraft | docx-editor | WordCraft | docx-editor | WordCraft | docx-editor |
| [C01-02 Font size and Chinese size names](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md) | Common | Correct | Deviation | Editable | Preserved only | same |  |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | Deviation | Correct | Editable | Partial | Partial | Preserved |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | Deviation | Missing | same |  | same |  |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) | Ordinary | Deviation | Missing | same |  | same |  |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Deviation | Correct | Editable | Partial | same |  |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | Wrong | Correct | same |  | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Deviation | Correct | Editable | Preserved only | same |  |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) | Ordinary | Wrong | Deviation | same |  | Partial | Preserved |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | Wrong | Correct | Editable | Preserved only | same |  |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | Deviation | Correct | Partial | Preserved only | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C04-04 Continue numbering and restart](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | Wrong | Deviation | Editable | Preserved only | Partial | Preserved |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Deviation | Correct | Editable | Preserved only | same |  |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | Deviation | Correct | same |  | Partial | Preserved |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | Wrong | Correct | Partial | Damaged | Partial | Preserved |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) | Common | Missing | Correct | Unavailable | Partial | Lost | Preserved |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Damaged | Editable | same |  |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | Wrong | Correct | same |  | Partial | Preserved |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Wrong | Deviation | same |  | Partial | Preserved |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | Deviation | Wrong | Editable | Partial | same |  |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Deviation | Missing | same |  | Partial | Preserved |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | Deviation | Wrong | Editable | Preserved only | Partial | Preserved |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | Wrong | Deviation | Preserved only | Partial | same |  |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) | Common | same |  | Partial | Preserved only | same |  |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md) | Ordinary | Wrong | Correct | same |  | Partial | Preserved |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | same |  | Partial | Editable | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | same |  | Partial | Editable | same |  |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | Deviation | Wrong | Editable | Preserved only | same |  |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Correct | Wrong | Editable | Preserved only | same |  |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Deviation | Wrong | Editable | Preserved only | same |  |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) | Common | same |  | Editable | Preserved only | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | Correct | Missing | Editable | Unavailable | same |  |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | Deviation | Missing | same |  | Partial | Preserved |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | Deviation | Wrong | same |  | same |  |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md) | Ordinary | Correct | Wrong | same |  | same |  |

## Screenshots, probe by probe

*C01-02 Font size and Chinese size names: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p02.webp)

*C01-02 Font size and Chinese size names: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-02-after.webp)

*C01-03 Underline type: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p03.webp)

*C01-03 Underline type: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-after.webp)

*C01-04 Strikethrough and double strikethrough: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p04.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p07.webp)

*C01-07 Highlight and character shading: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-07-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-07-after.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C01/reopen/export/p07.webp)

*C01-08 Character border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p08.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p09.webp)

*C01-12 Text effects: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p12.webp)

*C02-01 Alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p01.webp)

*C02-01 Alignment: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-after.webp)

*C02-05 Tab stops: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p05.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p06.webp)

*C02-06 Paragraph borders and shading: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-06-after.webp)

*C02-08 Drop cap and in margin: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p12.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C02/reopen/export/p12.webp)

*C02-09 Asian typography: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p13.webp)

*C02-09 Asian typography: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-09-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-after.webp)

*C02-10 Outline level: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p14.webp)

*C02-10 Outline level: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-after.webp)

*C03-01 Style inheritance chain: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p01.webp)

*C03-01 Style inheritance chain: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-after.webp)

*C03-02 Document defaults and the Normal style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p03.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p02.webp)

*C03-02 Document defaults and the Normal style: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-after.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p06.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p05.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p02.webp)

*C04-02 Chinese numbering: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-after.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p03.webp)

*C04-03 Heading numbering linked to heading styles: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-03-after.webp)

*C04-04 Continue numbering and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p04.webp)

*C04-04 Continue numbering and restart: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-04-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-04-after.webp)

*C04-05 Legal-style numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p05.webp)

*C04-05 Legal-style numbering: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-05-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p06.webp)

*C04-06 Bullets: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-after.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C04/reopen/export/p06.webp)

*C05-03 Section break types: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p05.webp)

*C05-03 Section break types: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-after.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p09.webp)

*C05-04 Columns: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-04-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-after.webp)

*C05-05 Document grid: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p10.webp)

*C05-05 Document grid: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-05-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-after.webp)

*C05-06 Page border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p11.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p11.webp)

*C05-07 Line numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p12.webp)

*C05-09 Text watermark and picture watermark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WordCraft p15](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p15.webp)
- ![docx-editor p15](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p15.webp)

*C05-09 Text watermark and picture watermark: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-09-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-after.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p15.webp)

*C05-10 Page background color: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![WordCraft p17](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p17.webp)
- ![docx-editor p17](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p17.webp)

*C06-03 Link to previous section and unlink: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p05.webp)

*C06-03 Link to previous section and unlink: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p07.webp)

*C06-04 Page number format and restart: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-04-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p11.webp)

*C06-05 Page X of Y: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-05-after.webp)

*C06-06 Pictures, tables and floating objects in headers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p13.webp)

*C07-02 Repeat header rows across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p02.webp)

*C07-02 Repeat header rows across pages: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-after.webp)

*C07-05 Diagonal header: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p08.webp)

*C07-05 Diagonal header: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-05-after.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C07/reopen/export/p08.webp)

*C07-06 Cell margins, vertical alignment and text direction: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p09.webp)

*C07-06 Cell margins, vertical alignment and text direction: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-after.webp)

*C07-07 Fixed column width and autofit to contents.: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p10.webp)

*C07-07 Fixed column width and autofit to contents.: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-07-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-07-after.webp)

*C07-09 Border conflicts and cell shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p12.webp)

*C07-09 Border conflicts and cell shading: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-09-after.webp)

*C07-10 Table alignment and indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p13.webp)

*C07-10 Table alignment and indent: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-10-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-after.webp)

*C07-11 Irregular table: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p14.webp)

*C07-11 Irregular table: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-11-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-after.webp)

*C08-01 In-line pictures: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p01.webp)

*C08-01 In-line pictures: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-01-after.webp)

*C08-03 Positioning base: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p03.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p05.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p05.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p06.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p06.webp)

*C08-07 Group object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p07.webp)

*C08-08 Text box and linked text boxes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p08.webp)

*C08-08 Text box and linked text boxes: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-08-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-08-after.webp)

*C08-10 WordArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p10.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p10.webp)

*C08-11 Drawing canvas: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p11.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p11.webp)

*C08-12 VML legacy shapes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p12.webp)

*C08-12 VML legacy shapes: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-12-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-after.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p12.webp)

*C09-01 Column chart and bar chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p01.webp)

*C09-01 Column chart and bar chart: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p02.webp)

*C09-02 Line chart and combo chart: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p03.webp)

*C09-03 Pie and doughnut charts: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-after.webp)

*C09-04 Scatter chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p04.webp)

*C10-02 Caption: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p02.webp)

*C10-02 Caption: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p03.webp)

*C10-03 Cross-reference: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-after.webp)

*C10-05 Date and document property fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p05.webp)

*C10-06 Calculation fields and IF fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p06.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p06.webp)

*C10-07 Mail merge field: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p07.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p07.webp)

*C10-08 Index: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p08.webp)

*C11-01 Footnote number format and per-page restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p01.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p03.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p06.webp)

*C11-03 Endnote position: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-03-after.webp)

*C11-04 Footnote separator and continuation separator: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p07.webp)

*C12-01 Insertion and deletion tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p01.webp)

*C12-01 Insertion and deletion tracked changes: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-after.webp)

*C12-02 Tracked formatting changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p02.webp)

*C12-06 Multiple authors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p06.webp)

*C12-06 Multiple authors: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-06-after.webp)

*C13-01 Inline equation: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p01.webp)

*C13-01 Inline equation: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-after.webp)

*C13-02 Display equations and equation numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p02.webp)

*C13-02 Display equations and equation numbers: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-02-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-after.webp)

*C13-03 Fraction, radical, superscript/subscript: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p03.webp)

*C13-03 Fraction, radical, superscript/subscript: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-03-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-after.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p04.webp)

*C13-04 Matrix and piecewise function: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-04-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-04-after.webp)

*C13-05 Integral, summation and limit: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p05.webp)

*C13-05 Integral, summation and limit: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-05-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-after.webp)

*C13-06 Legacy equation object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p06.webp)

*C13-06 Legacy equation object: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-06-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C14/edit/C14-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-after.webp)

*C14-02 Enclosed characters: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p02.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p02.webp)

*C14-05 Combine characters (merged characters): display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p05.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p05.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p06.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p01.webp)

*C15-01 Content controls: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C15/edit/C15-01-after.webp)
- ![docx-editor after editing](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-01-after.webp)

*C16-01 Right-to-left paragraphs and tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p01.webp)

*C16-02 Mixed CJK, Latin and Arabic text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p02.webp)

[All deductions of WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md)[All deductions of docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
