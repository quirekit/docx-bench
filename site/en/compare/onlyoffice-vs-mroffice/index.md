# ONLYOFFICE vs MROffice: DOCX compatibility compared

> HTML: https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-mroffice/ · zh-CN: https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-mroffice/index.md · en: https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-mroffice/index.md

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) | **74.7** | 68.0 | 80.1 | 83.1 | 69.4 | 65.1 | 50.0 | Docs Community / Desktop 10.0.0 |
| 2 | [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) | **78.8** | 70.4 | 78.8 | 100.0 | 74.6 | 59.3 | 83.3 | 0.1.10 |

The table lists only the 74 probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. Weighted, ONLYOFFICE leads by 113 weight points and MROffice by 175. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.

| Probe | Tier | Display | Display | Editing | Editing | Round trip | Round trip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Probe | Tier | ONLYOFFICE | MROffice | ONLYOFFICE | MROffice | ONLYOFFICE | MROffice |
| [C01-02 Font size and Chinese size names](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md) | Common | Wrong | Correct | Unavailable | Editable | Lost | Preserved |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) | Common | Wrong | Correct | Partial | Editable | Partial | Preserved |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) | Common | same |  | Partial | Editable | same |  |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) | Ordinary | Missing | Correct | same |  | Lost | Preserved |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) | Common | Missing | Correct | Unavailable | Editable | Lost | Preserved |
| [C01-10 Hidden text](https://quirekit.github.io/docx-bench/en/probes/C01-10/index.md) | Ordinary | Wrong | Correct | same |  | same |  |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) | Ordinary | Missing | Deviation | same |  | Lost | Preserved |
| [C01-13 Theme fonts and theme colors](https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) | Common | Wrong | Correct | Unavailable | Editable | Partial | Preserved |
| [C02-03 Line spacing](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) | Common | same |  | Partial | Editable | same |  |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) | Common | same |  | Partial | Editable | same |  |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) | Common | Wrong | Deviation | Unavailable | Editable | Partial | Preserved |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) | Common | Wrong | Deviation | Editable | Damaged | same |  |
| [C04-01 Multilevel list](https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) | Common | same |  | same |  | Partial | Preserved |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) | Common | same |  | Partial | Editable | same |  |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) | Common | Missing | Deviation | Unavailable | Editable | Lost | Preserved |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) | Ordinary | Correct | Missing | same |  | Partial | Preserved |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md) | Ordinary | Missing | Correct | same |  | Lost | Preserved |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) | Common | Deviation | Wrong | same |  | Partial | Preserved |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) | Common | same |  | Editable | Damaged | same |  |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) | Common | same |  | Editable | Damaged | same |  |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) | Common | Correct | Wrong | Editable | Damaged | same |  |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) | Common | same |  | Editable | Partial | same |  |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) | Common | Deviation | Correct | Partial | Editable | Partial | Preserved |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) | Common | Missing | Correct | Unavailable | Partial | Lost | Preserved |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) | Common | Wrong | Deviation | same |  | same |  |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) | Common | same |  | same |  | Partial | Preserved |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) | Common | same |  | Partial | Editable | same |  |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md) | Ordinary | Correct | Wrong | same |  | same |  |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) | Ordinary | Deviation | Correct | same |  | same |  |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) | Common | same |  | Editable | Partial | Lost | Preserved |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md) | Ordinary | Correct | Missing | same |  | same |  |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) | Rare | Deviation | Correct | same |  | Partial | Preserved |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) | Common | same |  | Editable | Partial | same |  |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md) | Ordinary | Correct | Deviation | same |  | Partial | Preserved |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) | Common | Deviation | Wrong | same |  | same |  |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) | Common | Deviation | Wrong | Editable | Partial | same |  |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) | Ordinary | Deviation | Wrong | same |  | same |  |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) | Common | same |  | Editable | Partial | same |  |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) | Ordinary | Correct | Deviation | same |  | same |  |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) | Common | same |  | Editable | Partial | same |  |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) | Common | Correct | Deviation | same |  | same |  |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) | Common | Deviation | Correct | same |  | same |  |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) | Common | Missing | Correct | Unavailable | Partial | Lost | Preserved |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) | Ordinary | same |  | same |  | Lost | Preserved |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md) | Ordinary | same |  | same |  | Lost | Preserved |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) | Common | Correct | Deviation | Editable | Partial | same |  |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md) | Ordinary | Correct | Deviation | same |  | Partial | Preserved |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) | Ordinary | Missing | Deviation | same |  | Partial | Preserved |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) | Rare | Wrong | Deviation | same |  | Partial | Preserved |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md) | Ordinary | Deviation | Correct | same |  | Partial | Preserved |
| [C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md) | Ordinary | same |  | same |  | Partial | Preserved |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md) | Ordinary | Deviation | Correct | same |  | Partial | Preserved |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md) | Ordinary | Correct | Deviation | same |  | Partial | Preserved |

## Screenshots, probe by probe

*C01-02 Font size and Chinese size names: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C01/p02.webp)

*C01-02 Font size and Chinese size names: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-02-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-after.webp)

*C01-03 Underline type: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C01/p03.webp)

*C01-03 Underline type: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-03-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-03-after.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p03.webp)

*C01-06 Character spacing and scale: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C01/p06.webp)

*C01-06 Character spacing and scale: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-06-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-06-after.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p06.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p06.webp)

*C01-07 Highlight and character shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C01/p07.webp)

*C01-07 Highlight and character shading: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-07-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-07-after.webp)

*C01-08 Character border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C01/p08.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p08.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p08.webp)

*C01-09 Emphasis mark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C01/p09.webp)

*C01-09 Emphasis mark: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-09-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-09-after.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p09.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p09.webp)

*C01-10 Hidden text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C01/p10.webp)

*C01-12 Text effects: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C01/p12.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p12.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p12.webp)

*C01-13 Theme fonts and theme colors: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C01/p13.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p13.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p13.webp)

*C02-01 Alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C02/p01.webp)

*C02-01 Alignment: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-01-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-01-after.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p01.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p01.webp)

*C02-03 Line spacing: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C02/p03.webp)

*C02-05 Tab stops: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C02/p05.webp)

*C02-05 Tab stops: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-05-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-05-after.webp)

*C02-06 Paragraph borders and shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C02/p06.webp)

*C02-06 Paragraph borders and shading: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-06-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-06-after.webp)

*C02-09 Asian typography: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C02/p13.webp)

*C02-09 Asian typography: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-09-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-09-after.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p13.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p13.webp)

*C02-10 Outline level: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C02/p14.webp)

*C03-01 Style inheritance chain: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C03/p01.webp)

*C03-01 Style inheritance chain: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-01-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-after.webp)

*C03-02 Document defaults and the Normal style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C03/p02.webp)

*C03-02 Document defaults and the Normal style: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-02-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-after.webp)

*C03-03 Character styles and linked styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C03/p03.webp)

*C03-04 Table styles and conditional formatting: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C03/p04.webp)

*C03-05 Direct formatting overriding styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C03/p05.webp)

*C03-05 Direct formatting overriding styles: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-05-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-after.webp)

*C04-01 Multilevel list: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C04/p01.webp)

*C04-01 Multilevel list: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-01-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-after.webp)

*C04-03 Heading numbering linked to heading styles: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C04/p03.webp)

*C04-06 Bullets: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C04/p06.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export/p06.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export-edited/p06.webp)

*C04-07 Tab and space after the number: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C04/p07.webp)

*C05-03 Section break types: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C05/p05.webp)

*C05-03 Section break types: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-03-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-03-after.webp)

*C05-04 Columns: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C05/p08.webp)

*C05-05 Document grid: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C05/p09.webp)

*C05-05 Document grid: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-05-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-05-after.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p10.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p10.webp)

*C05-06 Page border: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C05/p10.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p11.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p11.webp)

*C05-07 Line numbers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C05/p11.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p12.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p12.webp)

*C05-08 Page vertical alignment: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C05/p12.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p13.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p13.webp)

*C05-09 Text watermark and picture watermark: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C05/p14.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p15.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p15.webp)

*C06-01 Different first page: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C06/p01.webp)

*C06-01 Different first page: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-01-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-after.webp)

*C06-04 Page number format and restart: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C06/p07.webp)

*C06-04 Page number format and restart: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-04-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C06/p11.webp)

*C06-05 Page X of Y: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-05-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-after.webp)

*C06-06 Pictures, tables and floating objects in headers: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C06/p13.webp)

*C06-06 Pictures, tables and floating objects in headers: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-06-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-06-after.webp)

*C06-07 Header border line and distance from the edge: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C06/p14.webp)

*C06-07 Header border line and distance from the edge: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-07-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-07-after.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export/p14.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export-edited/p14.webp)

*C07-05 Diagonal header: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C07/p08.webp)

*C07-05 Diagonal header: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-05-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-05-after.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p08.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p08.webp)

*C07-06 Cell margins, vertical alignment and text direction: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C07/p09.webp)

*C07-09 Border conflicts and cell shading: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C07/p12.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p12.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p12.webp)

*C07-10 Table alignment and indent: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C07/p13.webp)

*C07-10 Table alignment and indent: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-10-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-10-after.webp)

*C08-02 Wrapping style: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C08/p02.webp)

*C08-02 Wrapping style: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-02-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-02-after.webp)

*C08-04 Crop, rotate and flip: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C08/p04.webp)

*C08-05 Preset shapes with fill and line: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C08/p05.webp)

*C08-06 Freeform curve and arrow: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C08/p06.webp)

*C08-08 Text box and linked text boxes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C08/p08.webp)

*C08-08 Text box and linked text boxes: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-08-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-08-after.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p08.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p08.webp)

*C08-09 SmartArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C08/p09.webp)

*C08-10 WordArt: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C08/p10.webp)

*C08-11 Drawing canvas: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C08/p11.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p11.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p11.webp)

*C10-02 Caption: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C10/p02.webp)

*C10-02 Caption: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-02-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C10/p03.webp)

*C10-03 Cross-reference: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-03-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-after.webp)

*C10-05 Date and document property fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C10/p05.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export/p05.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export-edited/p05.webp)

*C10-08 Index: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C10/p08.webp)

*C11-02 Long footnote continued across pages: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C11/p03.webp)

*C11-03 Endnote position: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p07.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C11/p06.webp)

*C11-03 Endnote position: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-03-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-after.webp)

*C11-04 Footnote separator and continuation separator: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p09.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C11/p07.webp)

*C12-01 Insertion and deletion tracked changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C12/p01.webp)

*C12-01 Insertion and deletion tracked changes: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-01-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-after.webp)

*C12-02 Tracked formatting changes: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C12/p02.webp)

*C12-03 Moved tracked change: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C12/p03.webp)

*C13-01 Inline equation: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C13/p01.webp)

*C13-03 Fraction, radical, superscript/subscript: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C13/p03.webp)

*C13-03 Fraction, radical, superscript/subscript: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-03-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-after.webp)

*C13-04 Matrix and piecewise function: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C13/p04.webp)

*C13-05 Integral, summation and limit: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C13/p05.webp)

*C14-01 Phonetic guide: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C14/p01.webp)

*C14-01 Phonetic guide: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/edit/C14-01-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-after.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p01.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p01.webp)

*C14-03 Horizontal in vertical: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C14/p03.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p03.webp)

*C14-04 Combine characters (two lines in one): display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C14/p04.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p04.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p04.webp)

*C14-06 Vertical text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C14/p06.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p03.webp)

*C15-01 Content controls: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C15/p01.webp)

*C15-01 Content controls: after editing*

- ![ONLYOFFICE after editing](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/edit/C15-01-after.webp)
- ![MROffice after editing](https://quirekit.github.io/docx-bench/img/mroffice/C15/edit/C15-01-after.webp)

*C15-02 Repeating section content control: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C15/p02.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export/p02.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export-edited/p02.webp)

*C15-03 Legacy form fields: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C15/p03.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export-edited/p03.webp)

*C16-01 Right-to-left paragraphs and tables: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C16/p01.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p01.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p01.webp)

*C16-02 Mixed CJK, Latin and Arabic text: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C16/p02.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p02.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p02.webp)

*C17-01 Restrict editing and read-only recommended: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C17/p01.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p01.webp)

*C17-02 Compatibility mode: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C17/p02.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p02.webp)

*C17-04 Theme: display, Word's reference on the left*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C17/p04.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p04.webp)

[All deductions of ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md)[All deductions of MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md)[Pick another pair](https://quirekit.github.io/docx-bench/en/compare/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
