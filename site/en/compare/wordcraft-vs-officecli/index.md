# WordCraft vs OfficeCLI: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-officecli/ · zh-CN: https://quirekit.github.io/docx-bench/compare/wordcraft-vs-officecli/index.md · en: https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-officecli/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) | **77.6** | 71.3 | 77.4 | 93.8 | 74.3 | 64.0 | 66.7 | 0.20.1 |
| 2 | [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) | **68.6** | 47.0 | 83.6 | 100.0 | 47.9 | 45.3 | 33.3 | 1.0.163 |

The table lists only the 80 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, WordCraft leads by 172 weight points and OfficeCLI by 101. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | WordCraft | OfficeCLI | WordCraft | OfficeCLI | WordCraft | OfficeCLI |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | Correct | Wrong | Partial | Editable | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | Deviation | Wrong | same |  | Partial | Preserved |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C01-13 Theme fonts and theme colors](https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C02-03 Line spacing](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md) | Common | Correct | Wrong | Editable | Partial | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | Correct | Deviation | Partial | Editable | same |  |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C04-01 Multilevel list](https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | same |  | Partial | Editable | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) | Common | Correct | Deviation | Partial | Editable | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | Wrong | Deviation | same |  | Partial | Preserved |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md) | Common | Correct | Deviation | Partial | Editable | same |  |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | Correct | Wrong | Partial | Editable | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | Deviation | Missing | Editable | Unavailable | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | same |  | same |  | Partial | Preserved |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | Correct | Deviation | Preserved only | Editable | same |  |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | same |  | Partial | Editable | same |  |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) | Common | Missing | Correct | Unavailable | Editable | Lost | Preserved |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Damaged | Editable | same |  |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md) | Common | same |  | Editable | Damaged | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | Correct | Wrong | Editable | Damaged | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | same |  | same |  | Partial | Preserved |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Deviation | Wrong | same |  | Partial | Preserved |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | Deviation | Missing | Editable | Unavailable | Partial | Preserved |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) | Common | same |  | Preserved only | Editable | same |  |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) | Common | Deviation | Wrong | Preserved only | Partial | same |  |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md) | Common | same |  | Partial | Editable | same |  |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md) | Ordinary | Wrong | Correct | same |  | Partial | Preserved |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Deviation | Wrong | Editable | Partial | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | Correct | Wrong | same |  | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | same |  | Partial | Editable | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) | Common | same |  | Editable | Partial | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | Deviation | Missing | same |  | Partial | Preserved |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md) | Rare | Correct | Deviation | same |  | same |  |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |

## Screenshots, probe by probe

*C01-03 Underline type: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C01/p03.webp)

*C01-04 Strikethrough and double strikethrough: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C01/p04.webp)

*C01-05 Superscript and subscript, raised and lowered position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C01/p05.webp)

*C01-05 Superscript and subscript, raised and lowered position: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-05-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C01/p07.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C01/reopen/export/p07.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p09.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C01/p09.webp)

*C01-09 Emphasis mark: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-09-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-09-after.webp)

*C01-13 Theme fonts and theme colors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p13.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C01/p13.webp)

*C02-03 Line spacing: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C02/p03.webp)

*C02-04 Spacing before and after: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C02/p04.webp)

*C02-04 Spacing before and after: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-04-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-04-after.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C02/p06.webp)

*C02-08 Drop cap and in margin: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C02/p12.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C02/reopen/export/p12.webp)

*C02-10 Outline level: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p14.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C02/p14.webp)

*C02-10 Outline level: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-10-after.webp)

*C03-03 Character styles and linked styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p04.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C03/p03.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p06.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C03/p05.webp)

*C04-01 Multilevel list: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C04/p01.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C04/p02.webp)

*C04-02 Chinese numbering: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-02-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-02-after.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C04/p03.webp)

*C04-05 Legal-style numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C04/p05.webp)

*C04-05 Legal-style numbering: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-05-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-05-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C04/p06.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C04/reopen/export/p06.webp)

*C04-07 Tab and space after the number: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C04/p07.webp)

*C05-02 Margins and gutter: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C05/p05.webp)

*C05-02 Margins and gutter: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-02-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-02-after.webp)

*C05-03 Section break types: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p05.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C05/p04.webp)

*C05-03 Section break types: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-03-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-03-after.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p09.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C05/p12.webp)

*C05-05 Document grid: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p10.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C05/p15.webp)

*C05-05 Document grid: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-05-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-05-after.webp)

*C05-06 Page border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p11.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C05/p16.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p11.webp)

*C05-07 Line numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p12.webp)
- ![OfficeCLI p19](https://quirekit.github.io/docx-bench/img/officecli/C05/p19.webp)

*C05-09 Text watermark and picture watermark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WordCraft p15](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p15.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C05/p01.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p15.webp)

*C05-10 Page background color: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![WordCraft p17](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p17.webp)
- ![OfficeCLI p27](https://quirekit.github.io/docx-bench/img/officecli/C05/p27.webp)

*C06-01 Different first page: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C06/p01.webp)

*C06-02 Different odd and even: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C06/p03.webp)

*C06-03 Link to previous section and unlink: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C06/p06.webp)

*C06-03 Link to previous section and unlink: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p07.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C06/p09.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p11.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C06/p14.webp)

*C06-05 Page X of Y: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-05-after.webp)

*C06-06 Pictures, tables and floating objects in headers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p13.webp)
- ![OfficeCLI p17](https://quirekit.github.io/docx-bench/img/officecli/C06/p17.webp)

*C06-07 Header border line and distance from the edge: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p14.webp)
- ![OfficeCLI p19](https://quirekit.github.io/docx-bench/img/officecli/C06/p19.webp)

*C06-07 Header border line and distance from the edge: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-07-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-07-after.webp)

*C07-01 Horizontal and vertical merging: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C07/p01.webp)

*C07-01 Horizontal and vertical merging: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-01-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-01-after.webp)

*C07-03 Rows breaking across pages and not breaking: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C07/p05.webp)

*C07-05 Diagonal header: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p08.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C07/p10.webp)

*C07-05 Diagonal header: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-05-after.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C07/reopen/export/p08.webp)

*C07-07 Fixed column width and autofit to contents.: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p10.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C07/p12.webp)

*C07-07 Fixed column width and autofit to contents.: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-07-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-07-after.webp)

*C07-09 Border conflicts and cell shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p12.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C07/p14.webp)

*C07-09 Border conflicts and cell shading: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-09-after.webp)

*C07-10 Table alignment and indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p13.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C07/p15.webp)

*C07-10 Table alignment and indent: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-10-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-10-after.webp)

*C07-11 Irregular table: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p14.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C07/p16.webp)

*C08-01 In-line pictures: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C08/p01.webp)

*C08-01 In-line pictures: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-01-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-01-after.webp)

*C08-02 Wrapping style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C08/p02.webp)

*C08-02 Wrapping style: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-02-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-02-after.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C08/p05.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p05.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C08/p06.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p06.webp)

*C08-07 Group object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C08/p07.webp)

*C08-08 Text box and linked text boxes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C08/p08.webp)

*C08-10 WordArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p10.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C08/p10.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p10.webp)

*C08-11 Drawing canvas: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p11.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C08/p11.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p11.webp)

*C08-12 VML legacy shapes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C08/p12.webp)

*C08-12 VML legacy shapes: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-12-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-12-after.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p12.webp)

*C09-01 Column chart and bar chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C09/p01.webp)

*C09-01 Column chart and bar chart: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-01-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C09/p02.webp)

*C09-02 Line chart and combo chart: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-02-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C09/p03.webp)

*C09-03 Pie and doughnut charts: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-03-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-03-after.webp)

*C10-01 Table of contents: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C10/p01.webp)

*C10-01 Table of contents: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-01-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-01-after.webp)

*C10-04 Hyperlinks and bookmarks: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C10/p04.webp)

*C10-04 Hyperlinks and bookmarks: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-04-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-04-after.webp)

*C10-05 Date and document property fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C10/p05.webp)

*C10-06 Calculation fields and IF fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C10/p06.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p06.webp)

*C10-07 Mail merge field: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C10/p07.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p07.webp)

*C10-08 Index: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C10/p08.webp)

*C11-01 Footnote number format and per-page restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C11/p01.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C11/p03.webp)

*C11-02 Long footnote continued across pages: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-02-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-02-after.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p06.webp)
- ![OfficeCLI p25](https://quirekit.github.io/docx-bench/img/officecli/C11/p25.webp)

*C11-04 Footnote separator and continuation separator: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p07.webp)
- ![OfficeCLI p26](https://quirekit.github.io/docx-bench/img/officecli/C11/p26.webp)

*C12-01 Insertion and deletion tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C12/p01.webp)

*C12-02 Tracked formatting changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C12/p02.webp)

*C12-03 Moved tracked change: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C12/p03.webp)

*C12-06 Multiple authors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C12/p06.webp)

*C12-06 Multiple authors: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-06-after.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C13/p04.webp)

*C13-06 Legacy equation object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C13/p06.webp)

*C13-06 Legacy equation object: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-06-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C14/edit/C14-01-after.webp)
- ![OfficeCLI after editing](https://quirekit.github.io/docx-bench/img/officecli/C14/edit/C14-01-after.webp)

*C14-02 Enclosed characters: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C14/p02.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p02.webp)

*C14-05 Combine characters (merged characters): display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C14/p05.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p05.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C14/p06.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C15/p01.webp)

*C15-02 Repeating section content control: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C15/p02.webp)

*C15-03 Legacy form fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C15/p03.webp)

*C16-02 Mixed CJK, Latin and Arabic text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C16/p02.webp)

*C16-03 Complex scripts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C16/p03.webp)

*C17-04 Theme: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C17/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C17/p04.webp)

[All deductions of WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md)[All deductions of OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
