# Why we built this benchmark

> HTML: https://quirekit.github.io/docx-bench/en/why/ · zh-CN: https://quirekit.github.io/docx-bench/why/index.md · en: https://quirekit.github.io/docx-bench/en/why/index.md

QuireKit builds document editors, and QuireKit Classic is one of the 13 editors tested here. This page explains why we chose to measure it in public, alongside mature office suites and this year's open-source and AI editors.

## New editors are hard to trust

People hesitate to adopt a new editor less because it lacks features than because they cannot predict how stable it is: will a Word file from a client open correctly, and will the client still be able to open it after it is edited and saved? Rather than tell you Classic is compatible, we measured it with a public yardstick. You can see where Classic stands today and where it still falls short, probe by probe, with screenshots and reasons, next to every other editor.

## How Classic is built

- **Not a wrapper.** Classic does not put a new interface on top of an existing office suite or conversion service. The first line of its DOCX conversion was written in March 2026. We built our own document syntax tree (LitAST) and the two-way conversion between the editor and DOCX, so every step from reading to editing to writing DOCX back is our own code, and when something breaks we can trace it to the root and fix it.
- **An open-source foundation.** The pagination and layout engine, canvas rendering and input method (IME) composition are our own work, open source under the MIT licence at [github.com/quirekit/quirekit](https://github.com/quirekit/quirekit). Classic is built on that open framework: we use it ourselves first.
- **Standard first, checked against Word.** Development implements the OOXML standard first; where the standard leaves room, Word's actual behaviour decides.

## What we are aiming for

- **AI-native.** Every product is designed from the start so AI can read and edit documents through it.
- **Everything in the browser.** Opening, editing, displaying, converting and downloading all happen in the browser, and files do not need to leave it. In this benchmark Classic opened, edited and exported DOCX locally in the browser.
- **Browser first, server optional.** We may later offer server-side parsing for faster integration, but the first goal is a complete editor suite that runs purely in the browser.

## How we keep it stable

- **Thousands of real documents.** Our internal regression corpus holds 3,923 distinct real-world DOCX files. In the 2026-11-19 baseline, 3,841 of them completed the full import, export and reopen cycle.
- **Problems found here get fixed.** We are closing the shortcomings this benchmark found in Classic, common and ordinary features first, and tick each one on the public [progress checklist](https://quirekit.github.io/docx-bench/en/classic-progress/index.md) as its fix lands; fixes are re-tested in the next round.

## This page and the results

This page is about our motives. The benchmark itself applies the same rules to every product and does not exempt Classic; see the [fairness note](https://quirekit.github.io/docx-bench/en/fairness/index.md) for how verdicts were made and blind-reviewed, and Classic's [product page](https://quirekit.github.io/docx-bench/en/products/classic/index.md) for every one of its deductions.

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
