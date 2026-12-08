# Method and scoring

> HTML: https://quirekit.github.io/docx-bench/en/method/ · zh-CN: https://quirekit.github.io/docx-bench/method/index.md · en: https://quirekit.github.io/docx-bench/en/method/index.md

## Which probes are common, ordinary and rare

Each probe is weighted by how often the feature appears in real documents. Below is every probe in each tier; click one to see its screenshots and verdicts in every editor.

### Common (weight 3, 73 probes)

Formatting found in almost every official document, contract, thesis or report: East Asian and Latin fonts, line spacing, indents, numbering, merged cells, headers and page numbers, footnotes, tracked changes.

- [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md) · Character formatting
- [C01-02 Font size and Chinese size names](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md) · Character formatting
- [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md) · Character formatting
- [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) · Character formatting
- [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) · Character formatting
- [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md) · Character formatting
- [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md) · Character formatting
- [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) · Paragraph
- [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md) · Paragraph
- [C02-03 Line spacing](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md) · Paragraph
- [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md) · Paragraph
- [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md) · Paragraph
- [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md) · Paragraph
- [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md) · Paragraph
- [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) · Paragraph
- [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) · Paragraph
- [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md) · Styles
- [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md) · Styles
- [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) · Styles
- [C04-01 Multilevel list](https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md) · Numbering and lists
- [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) · Numbering and lists
- [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) · Numbering and lists
- [C04-04 Continue numbering and restart](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md) · Numbering and lists
- [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) · Numbering and lists
- [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) · Numbering and lists
- [C05-01 Mixed paper sizes and orientations](https://quirekit.github.io/docx-bench/en/probes/C05-01/index.md) · Pages and sections
- [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md) · Pages and sections
- [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) · Pages and sections
- [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md) · Pages and sections
- [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md) · Pages and sections
- [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) · Pages and sections
- [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md) · Headers, footers and page numbers
- [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md) · Headers, footers and page numbers
- [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md) · Headers, footers and page numbers
- [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md) · Headers, footers and page numbers
- [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md) · Headers, footers and page numbers
- [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md) · Headers, footers and page numbers
- [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) · Headers, footers and page numbers
- [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) · Table
- [C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md) · Table
- [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) · Table
- [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) · Table
- [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md) · Table
- [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) · Table
- [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) · Table
- [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) · Table
- [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md) · Pictures and drawing
- [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md) · Pictures and drawing
- [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) · Pictures and drawing
- [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md) · Pictures and drawing
- [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) · Pictures and drawing
- [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) · Charts
- [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) · Charts
- [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) · Charts
- [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md) · Fields and references
- [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) · Fields and references
- [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) · Fields and references
- [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md) · Fields and references
- [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md) · Footnotes and endnotes
- [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) · Footnotes and endnotes
- [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md) · Footnotes and endnotes
- [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) · Review
- [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md) · Review
- [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md) · Review
- [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) · Review
- [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) · Equation
- [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md) · Equation
- [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) · Equation
- [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) · Equation
- [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) · Equation
- [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) · Equation
- [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) · Special Chinese typography
- [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md) · Controls and objects

### Ordinary (weight 2, 44 probes)

Formatting some documents use: drop caps, text effects, linked text boxes, SmartArt, legacy fields.

- [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md) · Character formatting
- [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) · Character formatting
- [C01-10 Hidden text](https://quirekit.github.io/docx-bench/en/probes/C01-10/index.md) · Character formatting
- [C01-11 All caps and small caps](https://quirekit.github.io/docx-bench/en/probes/C01-11/index.md) · Character formatting
- [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md) · Character formatting
- [C01-13 Theme fonts and theme colors](https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md) · Character formatting
- [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md) · Paragraph
- [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md) · Styles
- [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) · Styles
- [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md) · Numbering and lists
- [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md) · Pages and sections
- [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md) · Pages and sections
- [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md) · Pages and sections
- [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md) · Pages and sections
- [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md) · Table
- [C07-04 Nested tables](https://quirekit.github.io/docx-bench/en/probes/C07-04/index.md) · Table
- [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md) · Table
- [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md) · Pictures and drawing
- [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md) · Pictures and drawing
- [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md) · Pictures and drawing
- [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md) · Pictures and drawing
- [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md) · Pictures and drawing
- [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md) · Pictures and drawing
- [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) · Charts
- [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md) · Fields and references
- [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md) · Fields and references
- [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md) · Fields and references
- [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) · Fields and references
- [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) · Footnotes and endnotes
- [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md) · Review
- [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md) · Review
- [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) · Special Chinese typography
- [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) · Special Chinese typography
- [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md) · Special Chinese typography
- [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md) · Special Chinese typography
- [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md) · Special Chinese typography
- [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md) · Controls and objects
- [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) · Controls and objects
- [C15-04 Embedded Excel object](https://quirekit.github.io/docx-bench/en/probes/C15-04/index.md) · Controls and objects
- [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md) · Internationalization
- [C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md) · Document-level settings
- [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md) · Document-level settings
- [C17-03 Document properties and custom properties](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md) · Document-level settings
- [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md) · Document-level settings

### Rare (weight 1, 4 probes)

Features rarely met but that must not break when they appear: drawing canvases, right-to-left text, complex scripts, embedded fonts.

- [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) · Pictures and drawing
- [C15-05 Embedded fonts](https://quirekit.github.io/docx-bench/en/probes/C15-05/index.md) · Controls and objects
- [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md) · Internationalization
- [C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md) · Internationalization

## Grades

| Dimension | Full credit | Half credit | No credit | Not scored |
| --- | --- | --- | --- | --- |
| Display: does it look the same as in Word after opening | Correct | Deviation visibly different but still readable as intended | Wrong Missing | Pending review (the probe itself was faulty) |
| Editing: can the probe's edit be done in the UI | Editable | Partial only part done, or the export lost the change | Preserved only shown but not editable Damaged Unavailable | — |
| Round trip: is the saved file intact in Word | Preserved | Partial | Lost Corrupted Cannot export | — |

A different page count or page breaks moving are recorded but not penalised; glyph substitution caused by missing fonts is noted separately and not counted as a layout error. Round trip is checked twice, “as opened” (saved right after opening) and “after editing” (saved after the edit), each worth half of the probe's round-trip weight.

## Formula

1. Probe weight: common 3, ordinary 2, rare 1.
2. Dimension score = Σ(weight × grade credit) ÷ Σ(weight) × 100, with full credit 1, half 0.5 and none 0; probes not scored count in neither numerator nor denominator.
3. Editing compares only the 73 common probes every product was tested on, so every product has the same denominator. An edit judged Editable in the UI but only partly or not at all present in the exported DOCX counts as Partial.
4. Total = display × 0.5 + editing × 0.3 + round trip × 0.2. Display weighs most because nothing else matters for a file that is wrong as soon as it opens.

The weights and the 5:3:2 split are this benchmark's own choice. The unweighted raw counts and every verdict are public, so readers can recompute with their own weights.

## Full method

This benchmark answers one question: **when a real Word document is given to an editor, does it display correctly, edit normally, and stay intact in Word after saving?** All test files, steps, screenshots and raw results are public. Anyone can re-run the benchmark with the same files.

## 1. Products under test

Microsoft Word is the reference. Products fall into three layers: the professional benchmark marks the level of mature office engines and is a reference line, not a competitor; the peer comparison covers the open-source and AI editors that appeared in this round and is the main subject of the benchmark. The product list, versions, test entry points and licensing notes are in [products/](https://github.com/quirekit/docx-bench/blob/main/products/README.zh-CN.md).

| Layer | Products |
| --- | --- |
| Reference | Microsoft Word (Mac desktop) |
| Professional benchmark | WPS Office (desktop and web), ONLYOFFICE, LibreOffice, Yozo Office |
| Peer comparison | ArtCraft WordCraft, GenOffice, MROffice (MRNote), JitWord, Univer, OfficeCLI, docx-editor, QuireKit Classic |
| Engine lineage | ElyOffice (LibreOfficeKit), Euro-Office (an ONLYOFFICE fork) and other products that reuse a mature engine: find out where the engine comes from, then re-test a sample to see whether it matches the original engine |

**Engine lineage**: for every product we state who implements the editing model and DOCX reading and writing (in-house, a reused mature engine, a conversion library, or a closed-source component). The basis is public source code, dependency lists and official documentation, with a source cited for each item. Products that reuse a mature engine are re-tested on a sample only, and the conclusion is written as "matches / does not match the engine".

**Products not included**: products whose license does not allow benchmarking (such as the DOCX engine of SuperDoc) are not included in this benchmark.

QuireKit is developed by the author of this repository. To avoid "setting the exam and grading it yourself": the test files are public and finalized before the benchmark; the verdict criteria are written item by item into the file metadata; QuireKit's failures are recorded in the same format as other products' failures and are equally public; vendors are welcome to review against the same process and submit corrections.

**Probe scope**: the probes were designed and run by AI within the scope we set, covering the most common features plus the less common operations most people have run into. We cannot reproduce every edge case in Word and the probes may be incomplete; scores describe the existing probes only, not full DOCX compatibility.

## 2. Test files

There are three tiers. The **public set** goes into this repository and is open source; the **internal set** is run only on the author's machine, and only summary numbers are published, not the files. The public set is further divided by purpose into a regression set and a holdout set. Published scores come only from the holdout set; see 2.5.

### 2.1 Feature probes (public)

Each Word feature has one probe. Probes are grouped by category into probe documents: one document covers one category of features, and each probe takes its own page, with the probe id and the verdict points at the top of the page, so a screenshot can be attributed to a specific feature. Probe documents are made and saved with Microsoft Word, which guarantees the XML is how Word really writes it; page-by-page screenshots of Word's Print Layout are saved as the reference answer for display, and the PDF exported by Word as the reference for round trip and PDF export. The feature list is in `documents/probes/catalog.yaml`.

### 2.2 Real-scenario composite documents (public)

These cover real usage scenarios. Each document uses many features at once, to test pagination, references and layout when features are stacked:

| Scenario | Sourcing principle |
| --- | --- |
| Government official documents | Official documents published by state organs (Article 5 of the Copyright Law: not protected by copyright), choosing files without personal information; in addition, one complete layout sample built to GB/T 9704 (with a fictional organ name) |
| Theses / journal papers | Papers licensed for redistribution, such as CC BY, and public university and journal templates; those that do not meet the license go only into the internal set |
| Contracts, bidding documents | Self-made, with structure modeled on real files (table of contents, multilevel numbering, tables, signature pages, attachments) |
| Technical manuals, financial reports, exam papers, résumés, brochures | Self-made, each stressing in turn multilevel numbering and captions, large tables and charts, complex text and graphics with question numbers, floating objects, and text wrapping around images |

### 2.3 Open-source edge-case samples (public)

Selected from the test files of LibreOffice (MPL-2.0), Apache POI (Apache-2.0) and Open XML SDK (MIT), with the original licenses and sources retained. Many of these files come from real bug reports and are used to test malformed and edge-case markup.

### 2.4 Internal set (files not published)

The local corpus holds about 3,900 real DOCX files (documents from the public web, real contracts and official documents, user samples). Copyright and privacy do not allow publishing them; only the sampling method and summary numbers are published. The internal set is mainly used for QuireKit's own improvement and regression.

### 2.5 Regression set and holdout set

The author of this benchmark also develops QuireKit Classic, one of the products under test, and Classic has repeatedly been fixed against the probes. Scoring Classic on files it has been fixed on measures "questions it has already studied", not its real level on unfamiliar documents. So the test files are split into two groups by purpose:

| Group | Files | Purpose |
| --- | --- | --- |
| Regression set | `documents/probes` (feature probes), `documents/composite` (GW/PA composite documents) and the holdout sets published in earlier rounds | Development self-checks: locating defects, verifying fixes, preventing regressions. All products can be run on it, and its results do not enter the published scores |
| Holdout set | `documents/holdout` (a batch of about 30 real DOCX files each round) | The published total score, dimension scores and ranking are **taken only from the holdout set** |

Rules for the holdout set (see [documents/holdout/README.md](https://github.com/quirekit/docx-bench/blob/main/documents/holdout/README.md) for details):

- **No contact during development**: when fixing Classic, the holdout files and their Word reference pages must not be opened, rendered or cited, and must not be put into QuireKit's fixtures, corpus or documents.
- **Evaluate after freezing**: holdout files are rendered and judged only in the formal evaluation round on a frozen version. Record each product's version or commit first, then process the holdout set; do not change the version under test until judging is complete.
- **Replaced every round**: after results are published, this batch moves into the regression set, and the next round replaces it entirely with a newly collected batch. The new batch is compared by sha256 against the QuireKit corpus and all earlier batches to confirm there are no duplicates.
- **Sourcing rules** are the same as for composite documents: official documents publicly issued by state organs (Article 5 of the Copyright Law), and papers, reports, templates and forms published under CC BY. Source URL, license basis, sha256 and features are recorded file by file in the manifest, and files containing personal information are excluded.

Classic continues to use the regression set to fill in features. Regression-set scores may be attached to the report so readers can see development progress, but they must be labeled "regression set, fixed by the developer" and are not merged with holdout scores.

## 3. Evaluation dimensions

Each probe is judged on three items for each product, and composite documents get additional overall metrics. The weight of the three items is in 3.5.

### 3.1 Display

Compared with screenshots of Word's editing interface (Print Layout).

| Grade | Meaning |
| --- | --- |
| Correct | All verdict points are met |
| Deviation | The feature takes effect, but position, size, spacing, etc. are visibly different |
| Wrong | Displayed as something else, or affects the surrounding content |
| Missing | The content or feature is not displayed |

### 3.2 Editing

Modify the probe's feature itself in the product's interface, not just type next to it. The operation for each probe is written in the catalog's `op`, for example changing square wrapping to top and bottom, changing chart data, accepting a tracked change, or changing the text of an enclosed character.

| Grade | Meaning |
| --- | --- |
| Editable | The interface has an entry point, the operation can be completed, and the result is correct |
| Partial | Only part of the operation can be completed, or a detour is needed (for example, it can only be deleted and rebuilt, or only the source can be edited) |
| Preserved only (shown, not editable) | Displayed correctly and text around it can be edited, but the feature itself cannot be modified |
| Damaged | The feature is broken after the operation or after editing nearby content |
| Unavailable | Cannot be edited, or the whole document becomes a read-only preview |

The verdict is based on interface screenshots before and after the operation (saved as `<product>/<file>/edit/<probe>-before.png` and `-after.png`). After the operation, export a DOCX once and open it in Word to check that the change is preserved; a change that takes effect in the interface but is lost on export is downgraded to "Partial" and noted in the remarks. Probes whose display is "Missing" are still tested: a feature the product does not display usually cannot be edited either, and is recorded as "Unavailable". WPS Office (desktop) has the most mature editing engine apart from Word; its editing dimension is not tested item by item and is scored as all "Editable". WPS Office (web) is tested as usual.

### 3.3 Round trip

Each file is exported twice: an **as-opened export** (open and save as DOCX without editing) and an **after-editing export** (only type "【已编辑】" at the end of the first paragraph). The exported files are opened in Word:

| Grade | Meaning |
| --- | --- |
| Preserved | Displays in Word the same as the original file, and the local edit changed only the target position |
| Partial | The feature is still there but has changed |
| Lost | The feature or content is lost |
| Corrupted | Word prompts to repair, or cannot open it |
| Cannot export | The product cannot export DOCX, or can only export other formats |

In addition, an XML semantic comparison script counts the part-equivalence rate between the as-opened export and the original file, as a supplementary number.

The local edit changes one spot at the end of the first paragraph, so it tests whether the rest survives a small change; products that keep the original package and rewrite only the edited parts score full marks here easily. Whether larger edits reach the file is checked by the XML assertions of the editing dimension (3.2). When the local edit does not reach the exported file, the after-editing half is not graded Preserved: it is Lost when the product is shown to have dropped the change, otherwise pending review and re-tested. Files a script failed to export are likewise pending review until re-tested.

### 3.4 Overall metrics for composite documents

- Page count difference from Word, compared page by page against screenshots; the page count itself is only recorded and is not judged a defect on its own (see section 4);
- Whether references such as the table of contents, cross-references and page numbers are correct;
- Open time and editing lag (for large documents, peak memory and input latency are also measured);
- Whether Word prompts to repair after the round trip.

### 3.5 Dimension weights and scoring

The user's experience after importing a document goes in this order: did the appearance change, are the content and positions right; can it be edited; does export lose anything. The report orders the dimensions this way, and the total score combines them at 5 : 3 : 2:

| Dimension | Weight | What the user cannot accept |
| --- | --- | --- |
| Display | 50% | Appearance changed, content not displayed, wrong position |
| Editing | 30% | Visible but cannot be changed |
| Round trip | 20% | Things lost after export, or a corrupted file |

Other metrics such as open time, performance and PDF export are listed separately and do not count toward the total score.

**Capture basis for display**: display is judged on editing-interface screenshots only, which is what the user sees when opening the document; the Word reference is likewise a screenshot of Print Layout. No product's display is judged from a PDF or printout: an exported PDF often differs from the interface (enlarged line spacing, complex script not formed, font fallback, lost shading), and tracked changes, comments, hidden text and page backgrounds are not output. Web products and ONLYOFFICE (the local Docs web editor) are captured from the web editing interface; the desktop editors Word, WPS, LibreOffice, Euro-Office and WordCraft are captured page by page in Print Layout, with spelling squiggles off and review markup as each product shows it by default. OfficeCLI has no editing interface; its display is taken from its built-in HTML preview, which is not fully comparable with the other products' interfaces.

**PDF export**: each product outputs with its own "Export PDF" function, compared with the PDF exported by Word, and we also check whether the text can be extracted, whether fonts are embedded, and whether hyperlinks and bookmarks are preserved. PDF is used only for this metric, which is published separately and does not count toward the total score.

Within each dimension, probes are weighted by the catalog's `weight` (3 Common, 2 Ordinary, 1 Rare). The weight is the highest tier given by three bases (details in `documents/probes/weights-draft.zh-CN.md`, script `tools/weights/draft.py`): sampling: the occurrence rate in real Chinese-language source documents (public institution websites, gov.cn/edu.cn/org.cn from Common Crawl, real official documents; test suites and export artifacts excluded), 10% or more counts as 3, 2% or more as 2; standard: features reachable with one click on the Word and WPS ribbons count as at least 2; scenario: features needed by the scenarios of theses, official documents, contracts, reports, résumés, exam papers and forms count as 3, secondary uses count as 2. Display: Correct 1, Deviation 0.5, Wrong and Missing 0. Editing: Editable 1, Partial 0.5, the rest 0, counting only the Common probes tested on every product, with the number of probes in the comparison published with the results. Round trip: Preserved 1, Partial 0.5, the rest 0, with the as-opened export and the after-editing export each taking half. Items pending review count in neither numerator nor denominator. Besides the total score, the dimension scores and the three tier scores are published together, so that a single total does not hide a product's orientation.

## 4. Environment and fairness

- Reference: Microsoft Word for Mac (the version is recorded in each result's `environment.json`; 16.115.2 in this round). "Correct" means the same as when opened in Word, not conforming to the OOXML specification: the document's "original appearance" in the user's mind is how Word displays it, so even if a product follows the specification more closely, it is recorded as a difference whenever it differs from Word. The Mac and Windows versions share the same layout core; the main difference is the font environment (Mac lacks official-document fonts such as FangSong_GB2312 and Founder Small Standard Song). Font substitutions on the reference pages are noted in the verdict notes. Word's own compatibility special cases (such as compatibility mode) are judged by Word's actual behavior and are marked in the probe notes.
- The scoring rules (Deviation counts half, three weight tiers, dimensions 5 : 3 : 2) are conventions set by this benchmark. The report also publishes the unweighted raw counts so readers can recompute by their own rules.
- The fixed date, product versions, operating system, browser versions and font environment are written into each result's `environment.json`.
- Fonts: the files use fonts common in real documents (SimSun, SimHei, FangSong, KaiTi, Founder Small Standard Song, Times New Roman, Calibri, etc.). Glyph substitution caused by a product lacking a font is recorded separately as "Font substitution", and glyph differences are not counted as layout errors; but pagination differences caused by changed character widths are still recorded.
- Pagination and page count: small differences in line height, character width and line-breaking rules between layout engines for the same file all change pagination, and the desktop and web versions of the same vendor often differ too. A different page count, or a page break moved a few lines earlier or later, is only recorded and not judged a defect; it is judged only when pagination causes a specific error, for example a table losing its header row across pages, "keep lines together / keep with next" failing, content overflowing the page or being cut off, or headers, footers and page numbers misplaced.
- When Word and WPS display differently, Word is the reference, and WPS's differences are recorded as usual.
- Online products use an ordinary account registered by the author; features available in the free tier are tested in the free tier; features that need payment or a trial are noted with the edition.
- Only public-set files are uploaded to online products.

## 5. Evidence and reproduction

Evidence for each product and each file is kept in `results/<date>/<product>/<file>/`:

- `ui/`: page-by-page screenshots of the editing interface, the basis for display (web products keep them in `pages/`; for desktop products `pages/` is the rendering of the exported PDF, used only for PDF export);
- `export.docx`, `export-edited.docx`: the exported files;
- `word-reopen/`: page-by-page renderings of the exported files reopened in Word, through the same path as Word's PDF reference, used only for round trip;
- `verdict.json`: per-probe verdicts and remarks.

Scripts are in `tools/`: page-by-page interface capture of the desktop editors (`tools/ui/`), producing PDFs locally from Word, WPS and LibreOffice, screenshot alignment and diff images, XML semantic comparison, and summary report generation.

## 6. Improvement loop

The benchmark is also QuireKit's acceptance standard: every result for QuireKit other than "Correct / Preserved" goes into the defect ledger, is re-tested on the same files after a fix, and the change in each round is kept in the results. The public report reflects the latest round at the time of publication and gives the history of earlier rounds. The defect ledger and fix re-tests use only the regression set; results on the holdout set may enter the ledger only after publication, at which point those files have moved into the regression set.

## Judging rules

Item-by-item verdicts follow these rules. The grade definitions are in section 3 of the [Methodology](https://github.com/quirekit/docx-bench/blob/main/METHODOLOGY.zh-CN.md).

## Inputs

Under one round's results directory `results/<date>/`:

- `word/<file>/ui/pNN.png`: screenshots of Word's Print Layout, the reference for display.
- `<product>/<file>/ui/pNN.png`: page-by-page screenshots of the product's editing interface, the basis for display; web products keep them in `pages/`. Display never uses a PDF. OfficeCLI has no editing interface; its HTML preview (`pages/`) is used.
- `word/<file>/pages/pNN.png`: the rendering of the PDF exported by Word (identical to `documents/reference/word/`), the reference for round trip.
- `<product>/<file>/word-reopen/<export name>/pNN.png`: the DOCX exported by the product, reopened in Word and rendered. `export` is the as-opened export; `export-edited` is the export after typing "【已编辑】" at the end of the first non-empty paragraph.
- The original probe file `documents/probes/docx/<file>.docx`; the verdict points are in `check` in `documents/probes/catalog.yaml`.

Each probe page has a probe id heading at the top. Use the heading to find the matching position in each product's pages; when pagination differs, a probe may span two pages.

## Verdicts

- **Display**: compare the product's interface screenshot with Word's and give "Correct / Deviation / Wrong / Missing" according to the verdict points.
- **Round trip**: compare the pages of the exported file reopened in Word with the Word reference pages and give "Preserved / Partial / Lost / Corrupted / Cannot export". For the after-editing export, also check that "【已编辑】" appears only at the target position and that nothing else was changed.
- If you cannot see clearly, zoom in on a crop of the page first; if you still cannot tell what the probe should look like, read the XML of the probe DOCX to check.
- When the evidence is insufficient, write "Pending review". Do not guess.

## Differences that are not defects

- A different page count, or a page break moved a few lines earlier or later; judge only when pagination causes a specific error (a table losing its header row across pages, "keep lines together" failing, content overflowing or being cut off, misplaced page numbers, etc.).
- Glyph differences caused by a missing font are recorded as "Font substitution" in the notes and do not lower the grade; line-break differences caused by changed character widths likewise do not lower the grade.
- C05-10 page background: Word's interface shows the background color, while printing and PDF do not; judge on "the background color should show on screen".
- C10-05 date and time field: it refreshes on opening, so check only the format.
- An overall line spacing difference caused by the document grid (some products show line spacing about twice Word's, or tighter): judge it only on the C05-05 document grid probe; for other probes, write it in the notes and do not lower the grade.
- Editor interface markers (spell-check wavy lines, page corner marks, headers and footers faded while editing) are not differences.

## Features that can be judged only in the interface

Tracked-change marks, comments and replies, and the resolved state of comments are shown only in the editing interface, and exported PDFs or printouts usually do not include them. Display is judged on interface screenshots only, so these probes (the whole C12 category) are judged like any other. If the interface evidence is missing, write "Pending review".

## Records

For each category, write one `results/<date>/verdicts/<category id>.csv` (UTF-8 with BOM), with the columns:

`探针, 产品, 显示, 往返-原样, 往返-编辑, 页码, 说明`

(that is: Probe, Product, Display, Round trip (as opened), Round trip (after editing), Page, Notes; the column names in the files stay in Chinese)

- For the page, write the product page the verdict is based on, for example `p03`.
- In the notes, state the observed difference in one sentence; it is required for Deviation and worse.
- When the product has no corresponding export, leave the round trip columns empty.

## Fairness

Every product is judged by the same standard. QuireKit is the author's own product and is judged just as strictly; problems are written down clearly and serve as the later improvement list.

## Blind review

The formal display verdict uses blind review: the judge cannot see product names, to avoid "being both referee and player". Round trip and editing are not blind-reviewed for now.

### Materials

Generated by `tools/judge/blind.py`, re-runnable in one command:

`bash python3 tools/judge/blind.py prepare results/<date>`

- Output is `results/<date>/blind/pack/` (the judging material pack) and `results/<date>/blind/sealed/key.json` (the sealed letter-to-product table). Before a re-run, any existing pack, table and answer sheets are archived to `blind/archive/` and are not overwritten by the new round.
- Each probe has one directory `pack/probes/<probe>/`: `overview.png` is the overview (Word reference at top left, the other products as A, B, C…), and `ref.png` and `<letter>.png` are full-size crops for zooming in.
- The product order is shuffled separately for each probe, and reshuffled on every generation; the letter-to-product mapping is written only in the sealed file.
- Probe location follows the rules in the "Inputs" section of this document: locate by the probe id heading on the page, crop up to the next probe heading, and stitch pages in order when a probe spans pages. Headings are recognized by OCR; where a page cannot be recognized, crop by the positions of the neighboring probes and note it in the "notes" of `probes.json`.
- The capture basis is the same as METHODOLOGY 3.5: the Word reference and the desktop products use editing interface screenshots `ui/` (WPS paragraph drag handles on the left painted white), ONLYOFFICE uses Docs web editor screenshots, and WPS Office (web) uses the page area of editing interface screenshots (toolbar and status bar removed); for WPS Office (web), capture the whole page page by page without popup menus, otherwise probes cannot be located.
- Interface screenshots use the window's native pixels (such as macOS `screencapture -l <window>`), at no fewer than 3 pixels per point (Word at 150%, LibreOffice at 86%, Euro-Office at 113%; WordCraft uses its editor's page rendering at 3 pixels per point). In the 2026-12-05 round the WPS desktop screenshots are about 1.24 pixels per point, below this requirement; judge line weights on enlarged views. At too low a resolution, the editor draws thin lines as whole pixels, and a 0.5 pt table line looks more than twice as thick as in the Word reference.
- Keep only the page content area: crop away the interface background outside the page, the editor corner marks and page frame at the page edge, then tighten all four sides to the text ink, so that no product interface element appears. C05 page and sections and C06 header and footer are judged on page-level features, so the whole page is kept and not tightened.
- `pack/probes.json` lists each probe's name, verdict points (`check` in `catalog.yaml`), file, letters and notes; `pack/answer-template.csv` is the answer sheet template, with the columns `探针, 字母, 显示, 说明` (Probe, Letter, Display, Notes; column names stay in Chinese).
- The C12 review category can be judged only in the product interface (see the section above), and interface screenshots necessarily reveal the product, so it does not enter blind review by default; it is still judged by the original process and noted in the report.

### Judges

- A judge receives only the material pack `blind/pack/` and the original probe files `documents/probes/docx/` (read the XML to check what the probe should look like).
- A judge must not read the product directories under `results/<date>/`, `blind/sealed/`, `verdicts/`, notes or any logs, and must not guess or discuss product identity from visual characteristics; verdicts rest only on the images and the verdict points.
- The grades and "Differences that are not defects" follow the earlier sections of this document; write "Pending review" when the evidence is insufficient. A one-sentence note is required for Deviation and worse.
- Two judges judge independently without seeing each other's results, and they may be different people or different models. The answer sheets are saved as `blind/judgments/judge-1.csv` and `judge-2.csv`.

### Merging and arbitration

`bash python3 tools/judge/blind.py disagreements results/<date> # generates pack/arbitration.csv, letters only python3 tools/judge/blind.py reveal results/<date> # reveals, generating blind/revealed.csv`

- When both judges give the same grade, that is the blind review conclusion.
- Items on which they disagree go to a third party for arbitration: the arbiter likewise sees only the material pack, receives the two judges' grades and notes (without product names), and gives the final grade; the answer sheet is saved as `blind/judgments/arbiter.csv` (same columns as `arbitration.csv`).
- The mapping table is revealed only after every item has a conclusion. After the reveal, blind review conclusions are no longer changed; objections to a conclusion are recorded separately as a new round of review.
- The blind review conclusions are reported alongside the original non-blind verdicts, with the agreement rate and direction of deviation counted per product:

`bash python3 tools/judge/compare.py results/<date> --void <probes whose reference page is invalid>`

- Probes whose reference page itself is faulty (such as an empty Word reference page) are voided with `--void`, and counted in neither the blind review nor the original verdicts.
- If, after the reveal, it turns out that the wrong material was taken for a product, start a separate re-judging pack with `prepare --products <product>,<another product> --pack <pack name> --first-letter P`, shuffle it together with at least one other product and judge again; when comparing, replace with `compare.py --replace revealed-<pack name>.csv:<product>`.
- A misjudgment confirmed by review after the reveal (such as an artifact caused by screenshot resolution) does not change `revealed.csv`; record it in `blind/corrections.csv` (columns `探针, 产品, 盲评, 依据`, i.e. Probe, Product, Blind review, Basis; the basis states the review method and where the evidence is), and layer it on with `compare.py --correct corrections.csv` when comparing.

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
