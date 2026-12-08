"""Capture Microsoft Word editor pages (Print Layout, 150% zoom) as display reference screenshots.

python3 tools/ui/word.py <out-dir> <file.docx>...

Each input is copied under a unique name and opened in Word; only that copy's window is touched, since other
sessions may be driving Word at the same time. The window goes to the external 2x display with the ribbon hidden,
so a whole A4 page fits at 150% zoom (3 pixels per point). Pages are scrolled one at a time and the page (with
the comment and revision balloons beside it, when Word shows them) is cut out of a native-pixel window capture
into <out-dir>/<stem>/ui/pNN.png.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import capture, is_bg, last_page_height, page_box, page_runs, window_id  # noqa: E402

BOUNDS = (1740, 25, 3400, 1800)  # on the 2560x1440 external display; Word clamps the height to the screen


def osa(script: str, *args: str) -> str:
    """Run AppleScript with arguments.

    @param script Script source with an on run argv handler.
    @param args Arguments.
    @returns Standard output.
    """
    run = subprocess.run(["osascript", "-", *args], input=script, capture_output=True, text=True, timeout=300)
    if run.returncode:
        raise RuntimeError(run.stderr.strip())
    return run.stdout.strip()


SETUP = """on run argv
  set dn to item 1 of argv
  tell application "Microsoft Word"
    set d to document dn
    set w to active window of d
    set v to view of w
    set view type of v to print view
    set percentage of zoom of v to 150
    set show all of v to false
    set show spelling errors of d to false
    set show grammatical errors of d to false
    set bounds of w to {%d, %d, %d, %d}
    return compute statistics d statistic statistic pages
  end tell
end run""" % BOUNDS

# page scroll leaves the page top a few pixels under the view edge; one line back (about 12 points) shows the gap
# above it, and the next page scroll starts from the restored position.
SCROLL = """on run argv
  tell application "Microsoft Word"
    set w to active window of document (item 1 of argv)
    set how to item 2 of argv
    if how is "top" then
      repeat 100 times
        try
          small scroll w up 10
        on error
          exit repeat
        end try
      end repeat
    else if how is "next" then
      try
        page scroll w down 1
      on error
        -- near the document end Word refuses a whole page scroll; line scrolls get the rest of the way
        repeat 80 times
          try
            small scroll w down 1
          end try
        end repeat
      end try
      small scroll w up 1
    else
      small scroll w down 1
    end if
  end tell
end run"""

RIBBON = """on run argv
  tell application "Microsoft Word" to toggle ribbon (active window of document (item 1 of argv))
end run"""

CLOSE = """on run argv
  tell application "Microsoft Word" to close document (item 1 of argv) saving no
end run"""


def view_top(a: np.ndarray) -> int:
    """@returns First row of the document view: below the title bar and tab row, where the canvas starts."""
    left = is_bg(a[:, 20:200]).mean(axis=1) > 0.98
    for y in range(40, a.shape[0] // 3):
        if left[y:y + 40].all():
            return y
    raise RuntimeError("找不到文档区域")


def ribbon_hidden(a: np.ndarray) -> bool:
    """@returns Whether the document view starts right below the tab row (ribbon collapsed)."""
    return view_top(a) < 160


def shoot(src: Path, dest: Path, tmp: Path) -> dict:
    """Capture every page of one document.

    @returns Status record.
    """
    name = f"benchui-{src.stem.split('-')[0]}-{time.time_ns() % 10**6}"
    staged = tmp / f"{name}.docx"
    shutil.copyfile(src, staged)
    subprocess.run(["open", "-g", "-a", "Microsoft Word", str(staged)], check=True)
    for _ in range(120):
        try:
            pages = int(osa(SETUP, staged.name))
            break
        except RuntimeError:
            time.sleep(1)
    else:
        raise RuntimeError("Word 未打开文档")
    try:
        time.sleep(2)
        wid = window_id("Microsoft Word", name)
        raw = tmp / "raw.png"
        a = capture(wid, raw)
        if not ribbon_hidden(a):
            osa(RIBBON, staged.name)
        osa(SCROLL, staged.name, "top")
        out = dest / "ui"
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        boxes = []
        for i in range(1, pages + 1):
            if i > 1:
                osa(SCROLL, staged.name, "next")
            # Page scroll does not land exactly where pages of other sizes start: move a line at a time until
            # the whole page is in view, and move back afterwards so the next page scroll starts as before.
            moved = 0
            while True:
                a = capture(wid, raw)
                top, bottom = view_top(a), a.shape[0] - 70  # status bar
                try:
                    box = page_box(a, top, bottom, last_page_height(src, 3) if i == pages else None)
                    break
                except RuntimeError as exc:
                    runs = [r for r in page_runs(a, top, bottom + 1) if r[1] - r[0] > 600]
                    step = "down" if runs and runs[-1][1] > bottom and runs[-1][0] - top > 60 else "up"
                    if abs(moved) >= 4:
                        shutil.copyfile(raw, out / f"failed-p{i:02d}.png")
                        raise RuntimeError(f"p{i:02d}: {exc}") from exc
                    osa(SCROLL, staged.name, step)
                    moved += 1 if step == "down" else -1
            for _ in range(abs(moved)):
                osa(SCROLL, staged.name, "up" if moved > 0 else "restore")
            if i > 1:
                osa(SCROLL, staged.name, "restore")
            page = Image.fromarray(a).crop(box)
            if i > 1 and np.array_equal(np.asarray(page), np.asarray(Image.open(out / f"p{i - 1:02d}.png"))):
                raise RuntimeError(f"p{i:02d}: 与上一页相同，未能翻页")
            page.save(out / f"p{i:02d}.png")
            boxes.append(box)
        return {"file": src.name, "product": "word", "status": "ok", "pages": pages, "zoom": 150,
                "px_per_pt": 3, "boxes": boxes}
    finally:
        osa(CLOSE, staged.name)


def main() -> None:
    """Capture each input and write <stem>/ui/status.json."""
    out_dir, *files = sys.argv[1:]
    with tempfile.TemporaryDirectory() as tmp:
        for f in map(Path, files):
            dest = Path(out_dir) / f.stem
            try:
                status = shoot(f.resolve(), dest, Path(tmp))
            except Exception as exc:  # noqa: BLE001 - every failure is a recorded result
                status = {"file": f.name, "product": "word", "status": "failed", "error": str(exc)[:300]}
            (dest / "ui").mkdir(parents=True, exist_ok=True)
            (dest / "ui/status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n")
            print(json.dumps({k: v for k, v in status.items() if k != "boxes"}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
