# C12-02 Tracked formatting changes

> HTML: https://quirekit.github.io/docx-bench/en/probes/C12-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C12-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md

C12 Review · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Accept one formatting change
- **Test file**: [documents/probes/docx/C12-审阅.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C12-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Partial | Preserved | — |
| [MROffice](#mroffice) | Pending review | Editable | Pending review | Pending review |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Pending review | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Partial | Partial |
| [docx-editor](#docx-editor) | Pending review | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Pending review | Unavailable | Lost | Lost |
| [JitWord](#jitword) | Pending review | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged in the interface: formatting changes are listed in the comment box, consistent with all of Word's marks; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C12/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: According to the new pages: formatting change marks and change bars are shown, and "这几个字改为加粗" is outlined and bold; the paragraph with a paragraph formatting change has no change bar (Word has one)

**Editing** (UI verdict: Editable): With the cursor in the bold formatting change, "Review → Accept current change" removes the change mark and keeps the bold.

**Export check** (Preserved): Character formatting changes remaining: 2; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'still tracked'}

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C12/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The formatting change takes effect, both paragraphs have a change bar, and the formatting changes are listed one by one in the comments sidebar; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Clicking the tracked-change bubble and clicking the check mark on the card to accept the "bold" formatting change makes that rPrChange disappear from the export

**Export check** (Preserved): Character formatting changes remaining: 2; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'still tracked'}

*WPS Office (web) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C12/p02.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: According to the UI and the PDF with margin comments (pages-markup): the formatting change is marked in bold blue, and the original red italic look is overridden

**Editing** (UI verdict: Editable): Right-click → Accept Change accepts the formatting change "改为加粗"; the text stays bold and the tracked-change mark disappears.

**Export check** (Partial): Character formatting changes remaining: 0; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'accepted'}; the other character formatting changes have also disappeared (accepted together or lost on export).

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Pending review · Editing: Editable · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: Judged in the interface; this round lacks interface screenshots (ui); the export menu for a document with tracked changes has two items, "Keep revision marks / Final version", and the script could not export, so the round trip remains to be rerun

**Editing** (UI verdict: Editable): With the cursor in "这几个字改为加粗", clicking Review → Accept current change removes the formatting change mark there, and the other two formatting changes remain; in the export the rPrChange is removed there and w:b is kept, and the other two rPrChange are unchanged

**Export check** (Preserved): Character formatting changes remaining: 2; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'still tracked'}

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C12/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: According to the PDF with margin comments (pages-markup): the new formatting is shown correctly with a change bar

**Editing** (UI verdict: Editable): Review → Accept: with the cursor on the bold formatting change, accepting keeps the bold and the change balloon disappears; the other formatting changes are unaffected.

**Export check** (Preserved): Character formatting changes remaining: 2; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'still tracked'}

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The new formatting of bold, red italic and underline removed is displayed correctly, and the formatting change is marked with a wavy underline and a change bar; the paragraph with a paragraph formatting change has a change bar, and centering and first-line indent are correct; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Selected “这几个字改为加粗” → Review → Accept drop-down → Accept All Changes in Selection; the status bar says 1 change accepted, and the export removes that rPrChange and keeps the bold, with the other formatting changes unchanged; clicking the “Accept” button directly does nothing for the selection, and the balloon on the right does not disappear promptly

**Export check** (Preserved): Character formatting changes remaining: 2; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'still tracked'}

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C12/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Pending review · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The converter PDF contains no tracked changes or comments, and they were not viewed in the interface (the page shows only the new formatting, with no formatting-change marks)

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C12/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Web interface: formatting changes are marked with colored boxes and change bars, and the new formatting (bold, red italic, underline removed) is displayed correctly; round trip: paragraph formatting changes are lost

**Editing** (UI verdict: Editable): Collaboration → Next goes to the formatting change "这几个字改为加粗"; after accepting, the bold remains and the change mark disappears, and the other formatting changes are unchanged

**Export check** (Preserved): Character formatting changes remaining: 2; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'still tracked'}

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p02.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/reopen/export/p02.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/reopen/export-edited/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Pending review · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export keeps 4 w:rPrChange and w:pPrChange.

**Editing** (UI verdict: Editable): In the Changes panel, click ✓ to accept the first formatting change (bold); pending tracked changes go 19 → 18 and the text is still bold (font-weight 700).

**Export check** (Preserved): Character formatting changes remaining: 2; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'still tracked'}

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Character formatting changes are marked with a dotted underline, but paragraph formatting changes have no mark at all and no change bar.

**Editing** (UI verdict: Editable): set /revision[@id=8] revision.action=accept accepts the formatting change "these characters changed to bold"

**Export check** (Preserved): Character formatting changes remaining: 2; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'still tracked'}

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C12/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: In export, w:rPrChange/w:pPrChange are all lost; the formatting changes are accepted directly.

**Editing** (UI verdict: Unavailable): Tracked formatting changes are directly accepted with no change mark shown, and the interface has no Review tab

**Export check** (Partial): Character formatting changes remaining: 0; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'accepted'}; the other character formatting changes have also disappeared (accepted together or lost on export).

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C12/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Pending review · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Display to be checked in the interface; in the export the 3 w:rPrChange and 1 w:pPrChange are all lost, and the formatting changes are directly accepted

**Editing** (UI verdict: Unavailable): Tracked formatting changes are displayed directly in the changed formatting, with no change mark, and clicking does not pop up an accept/reject mini window, so an individual formatting change cannot be accepted

**Export check** (Partial): Character formatting changes remaining: 0; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'accepted'}; the other character formatting changes have also disappeared (accepted together or lost on export).

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-02-after.webp)

[← C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md) · [C12-03 Moved tracked change →](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
