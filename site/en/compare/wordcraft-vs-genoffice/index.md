# WordCraft vs GenOffice: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-genoffice/ · zh-CN: https://quirekit.github.io/docx-bench/compare/wordcraft-vs-genoffice/index.md · en: https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-genoffice/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) | **77.6** | 71.3 | 77.4 | 93.8 | 74.3 | 64.0 | 66.7 | 0.20.1 |
| 2 | [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) | **76.9** | 68.7 | 75.3 | 100.0 | 71.5 | 61.6 | 66.7 | 0.14.96 |

The table lists only the 63 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, WordCraft leads by 116 weight points and GenOffice by 126. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | WordCraft | GenOffice | WordCraft | GenOffice | WordCraft | GenOffice |
| [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | Correct | Wrong | Partial | Editable | same |  |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | Deviation | Correct | same |  | Partial | Preserved |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | Deviation | Correct | Preserved only | Editable | same |  |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) | Ordinary | Wrong | Deviation | same |  | Partial | Preserved |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | Wrong | Deviation | same |  | same |  |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | same |  | Partial | Editable | same |  |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | Wrong | Deviation | Editable | Partial | Partial | Preserved |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | Deviation | Missing | same |  | Partial | Preserved |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | Wrong | Correct | same |  | Partial | Preserved |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) | Common | same |  | Preserved only | Partial | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | Correct | Deviation | Preserved only | Editable | same |  |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) | Common | Deviation | Correct | Editable | Partial | same |  |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) | Common | Missing | Correct | Unavailable | Partial | Lost | Preserved |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | Damaged | Partial | same |  |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | same |  | Editable | Partial | same |  |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | same |  | same |  | Partial | Preserved |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | Deviation | Wrong | Editable | Partial | same |  |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Deviation | Wrong | same |  | Partial | Preserved |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) | Common | Deviation | Wrong | Editable | Partial | Partial | Preserved |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md) | Common | same |  | Partial | Editable | same |  |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md) | Ordinary | Wrong | Correct | same |  | Partial | Preserved |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) | Common | Deviation | Wrong | Editable | Partial | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | Correct | Wrong | Partial | Editable | same |  |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) | Common | Deviation | Correct | Partial | Editable | same |  |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Correct | Wrong | Editable | Damaged | same |  |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) | Ordinary | Missing | Deviation | same |  | same |  |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | Deviation | Correct | same |  | same |  |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |

## Screenshots, probe by probe

*C01-01 Separate East Asian and Latin fonts: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C01/p01.webp)

*C01-01 Separate East Asian and Latin fonts: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-after.webp)

*C01-04 Strikethrough and double strikethrough: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C01/p04.webp)

*C01-05 Superscript and subscript, raised and lowered position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C01/p05.webp)

*C01-05 Superscript and subscript, raised and lowered position: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C01/p07.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C01/reopen/export/p07.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C01/p09.webp)

*C01-09 Emphasis mark: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-09-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-09-after.webp)

*C02-02 Indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C02/p02.webp)

*C02-02 Indent: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-after.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C02/p06.webp)

*C02-08 Drop cap and in margin: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C02/p12.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C02/reopen/export/p12.webp)

*C02-09 Asian typography: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C02/p13.webp)

*C02-10 Outline level: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C02/p14.webp)

*C02-10 Outline level: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-10-after.webp)

*C03-03 Character styles and linked styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p04.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C03/p03.webp)

*C03-04 Table styles and conditional formatting: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p05.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C03/p04.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p06.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C03/p05.webp)

*C03-05 Direct formatting overriding styles: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-05-after.webp)

*C04-02 Chinese numbering: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C04/p02.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C04/p03.webp)

*C04-03 Heading numbering linked to heading styles: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-after.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)

*C04-06 Bullets: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C04/reopen/export/p06.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)

*C05-05 Document grid: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C05/p10.webp)

*C05-06 Page border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C05/p11.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p11.webp)

*C05-07 Line numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C05/p12.webp)

*C05-09 Text watermark and picture watermark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WordCraft p15](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p15.webp)
- ![GenOffice p15](https://quirekit.github.io/docx-bench/img/genoffice/C05/p15.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p15.webp)

*C06-01 Different first page: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)

*C06-01 Different first page: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-after.webp)

*C06-02 Different odd and even: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)

*C06-02 Different odd and even: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)

*C06-03 Link to previous section and unlink: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C06/p05.webp)

*C06-03 Link to previous section and unlink: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)

*C06-05 Page X of Y: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-05-after.webp)

*C06-06 Pictures, tables and floating objects in headers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C06/p13.webp)

*C06-06 Pictures, tables and floating objects in headers: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-06-after.webp)

*C06-07 Header border line and distance from the edge: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)

*C07-01 Horizontal and vertical merging: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C07/p01.webp)

*C07-01 Horizontal and vertical merging: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)

*C07-03 Rows breaking across pages and not breaking: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C07/p04.webp)

*C07-05 Diagonal header: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C07/p08.webp)

*C07-05 Diagonal header: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-05-after.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C07/reopen/export/p08.webp)

*C07-06 Cell margins, vertical alignment and text direction: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C07/p09.webp)

*C07-09 Border conflicts and cell shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)

*C07-09 Border conflicts and cell shading: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)

*C07-10 Table alignment and indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C07/p13.webp)

*C07-10 Table alignment and indent: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-10-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-after.webp)

*C07-11 Irregular table: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C07/p14.webp)

*C07-11 Irregular table: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-11-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-after.webp)

*C08-02 Wrapping style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C08/p02.webp)

*C08-02 Wrapping style: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-after.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p05.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p06.webp)

*C08-07 Group object: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C08/p07.webp)

*C08-08 Text box and linked text boxes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C08/p08.webp)

*C08-08 Text box and linked text boxes: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-08-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-after.webp)

*C08-10 WordArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C08/p10.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p10.webp)

*C08-11 Drawing canvas: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C08/p11.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p11.webp)

*C08-12 VML legacy shapes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C08/p12.webp)

*C08-12 VML legacy shapes: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-12-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-after.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p12.webp)

*C10-01 Table of contents: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C10/p01.webp)

*C10-01 Table of contents: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-after.webp)

*C10-04 Hyperlinks and bookmarks: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C10/p04.webp)

*C10-04 Hyperlinks and bookmarks: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-04-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-04-after.webp)

*C10-05 Date and document property fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C10/p05.webp)

*C10-06 Calculation fields and IF fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C10/p06.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p06.webp)

*C10-07 Mail merge field: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C10/p07.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p07.webp)

*C11-01 Footnote number format and per-page restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C11/p01.webp)

*C11-01 Footnote number format and per-page restart: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-after.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)

*C11-02 Long footnote continued across pages: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-02-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)

*C11-03 Endnote position: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-03-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-03-after.webp)

*C12-06 Multiple authors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C12/p06.webp)

*C12-06 Multiple authors: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-06-after.webp)

*C13-01 Inline equation: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C13/p04.webp)

*C13-04 Matrix and piecewise function: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-04-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-after.webp)

*C14-02 Enclosed characters: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C14/p02.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p02.webp)

*C14-03 Horizontal in vertical: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C14/p03.webp)

*C14-05 Combine characters (merged characters): display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C14/p05.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p05.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C14/p06.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C15/p01.webp)

*C15-01 Content controls: after editing*

- ![WordCraft after editing](https://quirekit.github.io/docx-bench/img/wordcraft/C15/edit/C15-01-after.webp)
- ![GenOffice after editing](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-after.webp)

*C15-03 Legacy form fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C15/p03.webp)

*C16-01 Right-to-left paragraphs and tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C16/p01.webp)

*C17-04 Theme: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C17/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C17/p04.webp)

[All deductions of WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md)[All deductions of GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
