# Fairness

> HTML: https://quirekit.github.io/docx-bench/en/fairness/ · zh-CN: https://quirekit.github.io/docx-bench/fairness/index.md · en: https://quirekit.github.io/docx-bench/en/fairness/index.md

## Point in time

All testing was done on **5–6 December 2026**. Each product's version is on the [products page](https://quirekit.github.io/docx-bench/en/products/index.md) and on every probe page. Every product keeps changing; this benchmark describes that point in time only, not later versions. We re-test in rounds, publish each round separately and keep earlier rounds available.

## Why we built this

QuireKit builds document editors (QuireKit Classic, one of the tested products, is ours), so we need an objective yardstick for how far we and our peers are from Word. We publish the whole yardstick: test files, grading rules, the screenshots and reason behind every cell, and every script. Anyone can re-test, or use it to measure their own product. The full story is on [why we built this](https://quirekit.github.io/docx-bench/en/why/index.md).

When the tester also builds a tested product, its verdicts invite doubt, so the practices below make the results checkable.

## How we keep it objective

1. **Word is the reference, not us.** “Correct” means it looks the same as Microsoft Word after opening. Even if a product follows the OOXML specification more closely, a difference from Word is recorded as a difference. This applies to Classic too.
2. **Same files, same operations.** Every product opens the same 17 probe documents, edits follow the same [protocol](https://github.com/quirekit/docx-bench/blob/main/tools/edit/PROTOCOL.zh-CN.md) (Chinese), and every export is checked in the same version of Word.
3. **Evidence for every verdict.** Each probe page has Word's reference screenshot, each product's screenshot, before/after edit screenshots and a written reason. All verdicts, test files and scripts are on [GitHub](https://github.com/quirekit/docx-bench), so anyone can re-test.
4. **Blind review.** Display verdicts went through a blind round: screenshots shuffled, product names replaced by letters, re-judged by two independent judges, with disagreements settled by a third. No bias in Classic's favour was found; Classic's original score was 0.3 points lower than the blind one. The original verdicts were stricter, not looser, on most competitors, and the ranking did not change after re-scoring. See the [blind pilot record](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/blind-pilot.zh-CN.md) (Chinese).
5. **Exported edits are checked by program.** Making a change in the UI is not enough: 73 XML assertions check whether the change actually exists in the exported DOCX. This applies to every product alike, and Classic lost among the most points from it (editing 79.5 → 76.0).
6. **No exemption for Classic.** Every Classic deduction is public on its [product page](https://quirekit.github.io/docx-bench/en/products/classic/index.md) like any other, and its issues are tracked in a [backlog](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/classic-backlog.zh-CN.md) (Chinese). Classic scores 84.9, behind WPS Office (desktop) at 96.7, and its display score is below WPS Office (web).
7. **No penalty for incidental differences.** Page count, page breaks moving and glyph substitution from missing fonts are recorded but not penalised, so no product loses points to the test machine's fonts.
8. **Products reusing an engine are handled separately.** Products such as Euro-Office and ElyDoc that reuse a mature engine are only sampled to confirm whether they match that engine, and are not scored twice.
9. **Replaceable weights.** The weights and the 5:3:2 split are our choice, so the unweighted raw counts and every verdict are published for anyone to recompute.

## Probe scope and limits

Probe coverage is limited: the 121 probes were designed and run by AI within the scope we set, covering the most common features plus the less common operations most people have run into. They cannot reproduce every edge case in Word and may be incomplete. Scores describe these probes only, not full DOCX compatibility.

The round trip makes one small edit at the end of the first paragraph, so it tests whether the rest survives a small change; products that keep the original package and rewrite only the edited parts score full marks here easily. Whether larger edits reach the file is checked by the 73 XML assertions of the editing dimension.

## How verdicts were made

Display and round-trip verdicts were made by an AI judge (Claude) against Word's reference screenshots; edits were performed in each product's UI and screenshotted, and round trips were checked by opening the exported files in Word. The blind review exists to test whether this approach favours the tester. The grading rules are on the [method page](https://quirekit.github.io/docx-bench/en/method/index.md).

## Corrections

If you build or use one of these products and think a verdict is wrong, please open a [GitHub issue](https://github.com/quirekit/docx-bench/issues) with a screenshot or version details. Once verified we correct the data and rebuild the site; the change history stays in the repository. If a product has been updated and you would like a re-test, tell us in Issues too.

Correction log:

- 2026-12-07, MROffice: the display of the 6 review probes had no screenshots and was not scored; it was re-tested and judged from new screenshots (2 correct, 3 deviated, 1 pending review). For the Chinese typography and document settings files the edited export did not contain the edit (the first cannot take input in page view, the second is read-only protected by the file itself), so the edited half of the round trip changed from preserved to pending review. The review file's export still redirects to a sign-in page while signed in and the cause is unclear, so its round trip stays pending review; counted as export failed, MROffice would total about 78.0 with the same rank. After the correction its total moves from 79.1 to 79.0.
- 2026-12-09, WPS Office (desktop): the 5 equation probes (C13-01 to C13-05) had been marked “Deviation” due to math-font fallback on the test machine, and the site and overview figures picked the PDF-export renders (which had missing-font mojibake) instead of the UI screenshots. Under the rule that glyph substitution from missing fonts is not penalised—matching how WPS Office (web) was judged—all 5 items are corrected to “Correct” and switched to the UI screenshots. Display moves from 91.4 to 93.9 and total from 95.4 to 96.7 with the same rank.

## Products not covered

Yozo Office has no macOS desktop version and was not tested this round. Products whose licence forbids benchmarking are not included.

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
