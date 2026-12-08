# DOCX Compatibility Benchmark Methodology

This benchmark answers one question: **when a real Word document is given to an editor, does it display correctly, edit normally, and stay intact in Word after saving?**
All test files, steps, screenshots and raw results are public. Anyone can re-run the benchmark with the same files.

## 1. Products under test

Microsoft Word is the reference. Products fall into three layers: the professional benchmark marks the level of mature office engines and is a reference line, not a competitor; the peer comparison covers the open-source and AI editors that appeared in this round and is the main subject of the benchmark. The product list, versions, test entry points and licensing notes are in [products/](products/README.zh-CN.md).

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

Each Word feature has one probe. Probes are grouped by category into probe documents: one document covers one category of features, and each probe takes its own page, with the probe id and the verdict points at the top of the page, so a screenshot can be attributed to a specific feature. Probe documents are made and saved with Microsoft Word, which guarantees the XML is how Word really writes it; page-by-page screenshots of Word's Print Layout are saved as the reference answer for display, and the PDF exported by Word as the reference for round trip and PDF export.
The feature list is in `documents/probes/catalog.yaml`.

### 2.2 Real-scenario composite documents (public)

These cover real usage scenarios. Each document uses many features at once, to test pagination, references and layout when features are stacked:

| Scenario | Sourcing principle |
| --- | --- |
| Government official documents | Official documents published by state organs (Article 5 of the Copyright Law: not protected by copyright), choosing files without personal information; in addition, one complete layout sample built to GB/T 9704 (with a fictional organ name) |
| Theses / journal papers | Papers licensed for redistribution, such as CC BY, and public university and journal templates; those that do not meet the license go only into the internal set |
| Contracts, bidding documents | Self-made, with structure modeled on real files (table of contents, multilevel numbering, tables, signature pages, attachments) |
| Technical manuals, financial reports, exam papers, résumés, brochures | Self-made, each stressing in turn multilevel numbering and captions, large tables and charts, complex text and graphics with question numbers, floating objects, and text wrapping around images |

### 2.3 Open-source edge-case samples (public)

Selected from the test files of LibreOffice (MPL-2.0), Apache POI (Apache-2.0) and Open XML SDK (MIT), with the original licenses and sources retained.
Many of these files come from real bug reports and are used to test malformed and edge-case markup.

### 2.4 Internal set (files not published)

The local corpus holds about 3,900 real DOCX files (documents from the public web, real contracts and official documents, user samples). Copyright and privacy do not allow publishing them; only the sampling method and summary numbers are published.
The internal set is mainly used for QuireKit's own improvement and regression.

### 2.5 Regression set and holdout set

The author of this benchmark also develops QuireKit Classic, one of the products under test, and Classic has repeatedly been fixed against the probes. Scoring Classic on files it has been fixed on measures "questions it has already studied", not its real level on unfamiliar documents. So the test files are split into two groups by purpose:

| Group | Files | Purpose |
| --- | --- | --- |
| Regression set | `documents/probes` (feature probes), `documents/composite` (GW/PA composite documents) and the holdout sets published in earlier rounds | Development self-checks: locating defects, verifying fixes, preventing regressions. All products can be run on it, and its results do not enter the published scores |
| Holdout set | `documents/holdout` (a batch of about 30 real DOCX files each round) | The published total score, dimension scores and ranking are **taken only from the holdout set** |

Rules for the holdout set (see [documents/holdout/README.md](documents/holdout/README.md) for details):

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

The verdict is based on interface screenshots before and after the operation (saved as `<product>/<file>/edit/<probe>-before.png` and `-after.png`). After the operation, export a DOCX once and open it in Word to check that the change is preserved; a change that takes effect in the interface but is lost on export is downgraded to "Partial" and noted in the remarks.
Probes whose display is "Missing" are still tested: a feature the product does not display usually cannot be edited either, and is recorded as "Unavailable".
WPS Office (desktop) has the most mature editing engine apart from Word; its editing dimension is not tested item by item and is scored as all "Editable". WPS Office (web) is tested as usual.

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

The local edit changes one spot at the end of the first paragraph, so it tests whether the rest survives a small change; products that keep the original package and rewrite only the edited parts score full marks here easily. Whether larger edits reach the file is checked by the XML assertions of the editing dimension (3.2).
When the local edit does not reach the exported file, the after-editing half is not graded Preserved: it is Lost when the product is shown to have dropped the change, otherwise pending review and re-tested. Files a script failed to export are likewise pending review until re-tested.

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

**Capture basis for display**: display is judged on editing-interface screenshots only, which is what the user sees when opening the document; the Word reference is likewise a screenshot of Print Layout.
No product's display is judged from a PDF or printout: an exported PDF often differs from the interface (enlarged line spacing, complex script not formed, font fallback, lost shading),
and tracked changes, comments, hidden text and page backgrounds are not output. Web products and ONLYOFFICE (the local Docs web editor) are captured from the web editing interface;
the desktop editors Word, WPS, LibreOffice, Euro-Office and WordCraft are captured page by page in Print Layout, with spelling squiggles off and review markup as each product shows it by default.
OfficeCLI has no editing interface; its display is taken from its built-in HTML preview, which is not fully comparable with the other products' interfaces.

**PDF export**: each product outputs with its own "Export PDF" function, compared with the PDF exported by Word, and we also check whether the text can be extracted, whether fonts are embedded, and whether hyperlinks and bookmarks are preserved.
PDF is used only for this metric, which is published separately and does not count toward the total score.

Within each dimension, probes are weighted by the catalog's `weight` (3 Common, 2 Ordinary, 1 Rare). The weight is the highest tier given by three bases (details in `documents/probes/weights-draft.zh-CN.md`, script `tools/weights/draft.py`):
sampling: the occurrence rate in real Chinese-language source documents (public institution websites, gov.cn/edu.cn/org.cn from Common Crawl, real official documents; test suites and export artifacts excluded), 10% or more counts as 3, 2% or more as 2; standard: features reachable with one click on the Word and WPS ribbons count as at least 2; scenario: features needed by the scenarios of theses, official documents, contracts, reports, résumés, exam papers and forms count as 3, secondary uses count as 2.
Display: Correct 1, Deviation 0.5, Wrong and Missing 0. Editing: Editable 1, Partial 0.5, the rest 0, counting only the Common probes tested on every product, with the number of probes in the comparison published with the results. Round trip: Preserved 1, Partial 0.5, the rest 0, with the as-opened export and the after-editing export each taking half. Items pending review count in neither numerator nor denominator.
Besides the total score, the dimension scores and the three tier scores are published together, so that a single total does not hide a product's orientation.

## 4. Environment and fairness

- Reference: Microsoft Word for Mac (the version is recorded in each result's `environment.json`; 16.115.2 in this round). "Correct" means the same as when opened in Word, not conforming to the OOXML specification: the document's "original appearance" in the user's mind is how Word displays it, so even if a product follows the specification more closely, it is recorded as a difference whenever it differs from Word.
  The Mac and Windows versions share the same layout core; the main difference is the font environment (Mac lacks official-document fonts such as FangSong_GB2312 and Founder Small Standard Song). Font substitutions on the reference pages are noted in the verdict notes.
  Word's own compatibility special cases (such as compatibility mode) are judged by Word's actual behavior and are marked in the probe notes.
- The scoring rules (Deviation counts half, three weight tiers, dimensions 5 : 3 : 2) are conventions set by this benchmark. The report also publishes the unweighted raw counts so readers can recompute by their own rules.
- The fixed date, product versions, operating system, browser versions and font environment are written into each result's `environment.json`.
- Fonts: the files use fonts common in real documents (SimSun, SimHei, FangSong, KaiTi, Founder Small Standard Song, Times New Roman, Calibri, etc.).
  Glyph substitution caused by a product lacking a font is recorded separately as "Font substitution", and glyph differences are not counted as layout errors; but pagination differences caused by changed character widths are still recorded.
- Pagination and page count: small differences in line height, character width and line-breaking rules between layout engines for the same file all change pagination,
  and the desktop and web versions of the same vendor often differ too. A different page count, or a page break moved a few lines earlier or later, is only recorded and not judged a defect;
  it is judged only when pagination causes a specific error, for example a table losing its header row across pages, "keep lines together / keep with next" failing, content overflowing the page or being cut off, or headers, footers and page numbers misplaced.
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

The benchmark is also QuireKit's acceptance standard: every result for QuireKit other than "Correct / Preserved" goes into the defect ledger, is re-tested on the same files after a fix, and the change in each round is kept in the results. The public report reflects the latest round at the time of publication and gives the history of earlier rounds.
The defect ledger and fix re-tests use only the regression set; results on the holdout set may enter the ledger only after publication, at which point those files have moved into the regression set.
