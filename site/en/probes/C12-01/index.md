# C12-01 Insertion and deletion tracked changes

> HTML: https://quirekit.github.io/docx-bench/en/probes/C12-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C12-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md

C12 Review · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Accept one insertion and reject one deletion
- **Test file**: [documents/probes/docx/C12-审阅.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C12-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Pending review | Partial | Pending review | Pending review |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Pending review | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Pending review | Unavailable | Lost | Lost |
| [JitWord](#jitword) | Pending review | Editable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged in the interface (all markup): inserted rows display inline, and deletions are not inline and are only listed in the right comment box; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C12/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The new pages draw the inserted underline, deleted strikethrough, whole-paragraph deletion and change bar (consistent with ui/p01); tracked-change colors are by type rather than author color; the round trip matches the original file, and "【已编辑】" appears only in the first paragraph

**Editing** (UI verdict: Editable): With the cursor in a tracked change, "Review → Accept current change" accepts the insertion "周四" and "Reject current change" rejects the deletion "两天"; the result is correct.

**Export check** (Preserved): Accepted insertions ['周四'], rejected (restored) deletions ['两天']; tracked changes remaining: 4.

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C12/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged in the interface (including a wide-screen screenshot with the comments sidebar): inserted underline and change bar are correct, but deleted content is not shown inline and is only listed in the right comments sidebar; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): On the change card, "Insert: 周四" is accepted and "Delete: 两天" is rejected directly; in the export both changes disappear and the text is kept as expected, and the other changes are unchanged

**Export check** (Preserved): Accepted insertions ['周四'], rejected (restored) deletions ['两天']; tracked changes remaining: 4.

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C12/p01.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: According to the UI and the PDF with margin comments (pages-markup): insertion and deletion marks and the change bar on the left match Word; after the round trip the spacing between Chinese and digits changes slightly

**Editing** (UI verdict: Editable): Right-click → Accept Change accepts the whole inserted paragraph; right-click → Reject Change restores the deleted "两天" as body text.

**Export check** (Preserved): Accepted insertions ['这是整段插入的新段落'], rejected (restored) deletions ['两天']; tracked changes remaining: 4.

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Pending review · Editing: Partial · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: Judged in the interface; this round lacks interface screenshots (ui); the export menu for a document with tracked changes has two items, "Keep revision marks / Final version", and the script could not export, so the round trip remains to be rerun

**Editing** (UI verdict: Editable): Review tab: place the cursor in the inserted "周四" and click Accept Current Change, and in the deleted "两天" click Reject Current Change; both tracked-change marks disappear and the text is kept as expected; the other tracked changes are unaffected.

**Export check** (Partial): Accepted insertions ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落'], rejected (restored) deletions ['两天']; tracked changes remaining: 0; no tracked-change marks remain in the export, and the other tracked changes were accepted together or lost.

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C12/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: According to the PDF with margin comments (pages-markup): insertion and deletion marks and change bars match Word; after the round trip the tracked change author colors differ

**Editing** (UI verdict: Editable): Review → Accept accepts the insertion "请各部门提前十分钟到场", and Review → Reject rejects the deletion, after which "周二" is restored as body text; the other tracked changes are unchanged.

**Export check** (Preserved): Accepted insertions ['请各部门提前十分钟到场'], rejected (restored) deletions ['周二']; tracked changes remaining: 4.

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Inserted underline, deleted strikethrough, whole-paragraph insertion and deletion, and the change bar match Word; the deleted paragraph shows a paragraph mark at its end; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Right-click the inserted revision → Accept Insertion, right-click the deleted revision → Reject Deletion: "周四" becomes body text, "两天" is restored, and the other tracked changes are kept.

**Export check** (Preserved): Accepted insertions ['周四'], rejected (restored) deletions ['两天']; tracked changes remaining: 4.

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C12/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: According to the converter PDF: insertion underlines and deletion strikethroughs are both shown, and whole paragraph insertions and deletions include the paragraph mark; no change bars in the margin

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C12/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Web interface: insertions and deletions are shown with author-colored underline/strikethrough, and whole-paragraph insertions and deletions include the paragraph mark; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Collaboration → Next goes to the deletion change "周二"; after rejecting, it returns to ordinary text; pressing Next again goes to the insertion change "周四"; after accepting, it becomes ordinary text; the other changes are unchanged

**Export check** (Preserved): Accepted insertions ['周四'], rejected (restored) deletions ['周二']; tracked changes remaining: 6.

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Pending review · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Display to be checked in the interface; the export preserves all w:ins/w:del and the four authors, matching the original file in Word; "【已编辑】" appears only in the first paragraph

**Editing** (UI verdict: Editable): In the Changes panel on the right, click ✓ to accept the insertion "请各部门提前十分钟到场" and × to reject the deletion "两天"; pending tracked changes go 21 → 19 and "两天" is restored as body text.

**Export check** (Partial): Accepted insertions ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落'], rejected (restored) deletions ['两天']; tracked changes remaining: 0; no tracked-change marks remain in the export, and the other tracked changes were accepted together or lost.

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The HTML preview shows insertions underlined and deletions struck through, but insertions are green and deletions red (colored by type, not by author), with no change bars; round trip saves as opened, and "【已编辑】" appears only in the first paragraph

**Editing** (UI verdict: Editable): set /revision[@id=1] revision.action=accept accepts the insertion "周四", and set /revision[@id=3] revision.action=reject rejects the deletion "两天"

**Export check** (Preserved): Accepted insertions ['周四'], rejected (restored) deletions ['两天']; tracked changes remaining: 4.

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C12/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Display to be checked in the interface; in the exported DOCX all w:ins/w:del are gone, the tracked changes are directly accepted (deleted content is dropped, inserted content becomes plain text), and the comments part is also deleted; "【已编辑】" appears only in the first paragraph

**Editing** (UI verdict: Unavailable): Tracked change content shows no change marks, and the UI has no Review tab and no entry for accepting or rejecting changes

**Export check** (Partial): Accepted insertions ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落'], rejected (restored) deletions: none; tracked changes remaining: 0.

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C12/p01.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Pending review · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Display to be checked in the interface; the export preserves 4 w:ins, 4 w:del and the authors, and matches the original file in Word; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading, and the rest is the same as the as-opened export

**Editing** (UI verdict: Editable): Clicking a tracked change pops up an "Insert/Delete Accept Reject" mini window; the insertion "周四" can be accepted and the deletion "周二" rejected one by one; in the export both become plain text and the other tracked changes are still preserved

**Export check** (Preserved): Accepted insertions ['周四'], rejected (restored) deletions ['周二']; tracked changes remaining: 4.

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-01-after.webp)

[← C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md) · [C12-02 Tracked formatting changes →](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
