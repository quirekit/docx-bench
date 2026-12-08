"""Capture LibreOffice Writer editor pages as display screenshots.

python3 tools/ui/libreoffice.py <out-dir> <file.docx>...

LibreOffice runs a Python macro (lo_macro.py, copied into the user profile) to open a copy of each input visibly,
hide toolbars, sidebar, rulers and the spelling underline, and zoom to 86% (about 3 pixels per point on a 2x
display: LibreOffice's 100% is larger than true size). The view is scrolled a screen at a time by clicking the
scroll bar through LibreOffice's toolkit robot, and each view is captured at native pixels. The captures are joined
at their place in the document (the view data gives the visible area) and the pages are cut out of the joined image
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
from common import capture, is_bg, page_runs, trim_box, window_bounds, window_id  # noqa: E402

SOFFICE = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
PROFILE = Path.home() / "Library/Application Support/LibreOffice/4/user"
JOB = PROFILE / "benchui-job.json"
ZOOM = 86
BOUNDS = (1740, 30, 1660, 1410)  # global points, on the 2560x1440 external display


def job(tmp: Path, **kw) -> dict:
    """Hand one job to the macro in the running LibreOffice and wait for its result."""
    kw |= {"seq": time.time_ns(), "result": str(tmp / "result.json")}
    Path(kw["result"]).unlink(missing_ok=True)
    JOB.write_text(json.dumps(kw), encoding="utf-8")
    subprocess.run([SOFFICE, "vnd.sun.star.script:benchui.py$run?language=Python&location=user"],
                   capture_output=True, timeout=120)
    for _ in range(600):
        try:
            r = json.loads(Path(kw["result"]).read_text())
            if r["seq"] == kw["seq"]:
                if not r["ok"]:
                    raise RuntimeError(r["error"])
                return r
        except (FileNotFoundError, json.JSONDecodeError):
            pass
        time.sleep(0.2)
    raise RuntimeError(f"LibreOffice 未响应 {kw['op']}")


def view_top(a: np.ndarray) -> int:
    """@returns First row of the document view, below the title bar."""
    left = is_bg(a[:, 20:200]).mean(axis=1) > 0.98
    for y in range(20, a.shape[0] // 3):
        if left[y:y + 30].all():
            return y
    raise RuntimeError("找不到文档区域")


class View:
    """One capture of the view with its place in the document.

    @param a Capture.
    @param vd View data: cursor left; cursor top; zoom; visible left; top; right; bottom (twips).
    """

    def __init__(self, a: np.ndarray, vd: list[str]):
        self.a, self.top, self.bottom = a, view_top(a), a.shape[0] - 6
        self.vis_top, self.vis_bottom = int(vd[4]), int(vd[6])
        self.k = (self.bottom - self.top) / (self.vis_bottom - self.vis_top)  # pixels per twip

    def doc_top(self) -> int:
        """@returns Document pixel row of the first view row."""
        return round(self.vis_top * self.k)


def sweep(tmp: Path, staged: Path, wid: int) -> list[View]:
    """Scroll from the top of the document to its end a screen at a time, capturing every view.

    @returns Captures in document order.
    """
    raw = tmp / "raw.png"
    vd = job(tmp, op="viewdata", path=str(staged))["viewdata"].split(";")
    views = [View(capture(wid, raw), vd)]
    # Page clicks stop once the thumb covers the click point, which can be just short of the end.
    for how in ["page"] * 400 + ["end"]:
        job(tmp, op="scroll", path=str(staged), how=how)
        for _ in range(15):  # the click is handled after the macro returns
            time.sleep(0.2)
            vd = job(tmp, op="viewdata", path=str(staged))["viewdata"].split(";")
            if int(vd[4]) != views[-1].vis_top:
                views.append(View(capture(wid, raw), vd))
                break
        else:
            if how == "end":
                return views
            break
    job(tmp, op="scroll", path=str(staged), how="end")
    time.sleep(1.5)
    vd = job(tmp, op="viewdata", path=str(staged))["viewdata"].split(";")
    if int(vd[4]) != views[-1].vis_top:
        views.append(View(capture(wid, raw), vd))
    return views


def stitch(views: list[View]) -> np.ndarray:
    """Join the captures in document order. Each one goes below the previous one by the offset the view data gives,
    fixed to the shift (within 6 pixels) at which the overlapping rows agree; a seam where none agrees is refused.

    @returns The document as one tall image.
    """
    parts, place = [views[0].a[views[0].top:views[0].bottom]], [0]
    for prev, v in zip(views, views[1:]):
        a, b = parts[-1], v.a[v.top:v.bottom]
        guess = v.doc_top() - prev.doc_top()
        if guess >= len(a) - 50:
            raise RuntimeError(f"视图跳过了 {guess - len(a)} 行")
        best = None
        for shift in range(guess - 6, guess + 7):
            n = min(len(a) - shift, len(b))
            # share of differing pixels, leaving out the window edges where the overlay scroll bar comes and goes
            diff = (np.abs(a[shift:shift + n, 60:-80].astype(int) - b[:n, 60:-80].astype(int)).max(axis=2) > 10).mean()
            # blank overlaps agree at several shifts; take the one nearest the view data
            if best is None or (diff, abs(shift - guess)) < (best[0], abs(best[1] - guess)):
                best = (diff, shift)
        if best[0] > 0.001:
            raise RuntimeError(f"拼接不吻合 {best}")
        parts.append(b)
        place.append(place[-1] + best[1])
    canvas = np.zeros((place[-1] + len(parts[-1]), parts[0].shape[1], 3), np.uint8)
    for y, part in zip(place, parts):
        canvas[y:y + len(part)] = part
    stitch.seams = place
    return canvas


def page_edges(a: np.ndarray, box: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    """Cut a page box vertically to LibreOffice's page frame, a gray line across the page's top and bottom; below the
    bottom one LibreOffice draws a page-style marker band that is not part of the page.

    @returns The box from the top frame line to the bottom one.
    """
    x0, y0, x1, y1 = box
    lo, hi = max(0, y0 - 12), min(len(a), y1 + 12)  # a frame line can sit a few background rows off the page
    # Over half the width: comments beside the page widen the box past the frame line.
    frame = (np.abs(a[lo:hi, x0 + 40:x1 - 40].astype(int) - 153).max(axis=2) <= 12).mean(axis=1) > 0.5
    rows = np.where(frame)[0] + lo
    lines = [g for g in np.split(rows, np.where(np.diff(rows) > 1)[0] + 1) if len(g)]
    if len(lines) < 2:
        raise RuntimeError("找不到页框线")
    top = lines[0]
    # The bottom line inside the box; only when there is none, the first one below it (the next page's top line
    # also lies below the box).
    inside = [g for g in lines[1:] if g[0] < y1]
    bottom = inside[-1] if inside else lines[1]
    if bottom[-1] - top[0] < 600:
        raise RuntimeError("找不到页框线")
    return x0, int(top[0]), x1, int(bottom[-1]) + 1


def shoot(src: Path, dest: Path, tmp: Path) -> dict:
    """Capture every page of one document.

    @returns Status record.
    """
    name = f"benchui-{src.stem.split('-')[0]}-{time.time_ns() % 10**6}"
    staged = tmp / f"{name}.docx"
    shutil.copyfile(src, staged)
    opened = job(tmp, op="open", path=str(staged), zoom=ZOOM, bounds=BOUNDS)
    try:
        time.sleep(2)
        wid = window_id("LibreOffice", name)
        x, y, w, h = window_bounds("LibreOffice", wid)
        if (x, y) != BOUNDS[:2]:  # the macro's coordinates are relative to the screen the window opened on
            job(tmp, op="bounds", path=str(staged), bounds=[BOUNDS[0] * 2 - x, BOUNDS[1] * 2 - y, *BOUNDS[2:]])
            time.sleep(1)
            if window_bounds("LibreOffice", wid)[:2] != BOUNDS[:2]:
                raise RuntimeError("无法摆放窗口")
        pages = opened["pages"]
        views = sweep(tmp, staged, wid)
        strip = stitch(views)
        out = dest / "ui"
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        runs = [r for r in page_runs(strip, 0, len(strip)) if r[1] - r[0] > 600]
        shown = len(list((dest / "pages").glob("p*.png")))
        if len(runs) != pages and len(runs) == shown:
            pages = shown  # PageCount includes the blank pages inserted for odd/even section starts, which the view hides
        if len(runs) != pages:
            Image.fromarray(strip).save(out / "failed-strip.png")
            raise RuntimeError(f"拼出 {len(runs)} 页，应为 {pages} 页")
        boxes = []
        for i, (y0, y1) in enumerate(runs, 1):
            if y1 >= len(strip) - 2:
                raise RuntimeError(f"p{i:02d}: 页面下沿不在截图内")
            box = trim_box(strip, y0, y1)
            try:
                box = page_edges(strip, box)
            except RuntimeError as exc:
                Image.fromarray(strip).crop(box).save(out / f"failed-p{i:02d}.png")
                Image.fromarray(strip).save(out / "failed-strip.png")
                (out / "failed-seams.json").write_text(json.dumps({"seams": stitch.seams, "box": box}))
                raise RuntimeError(f"p{i:02d}: {exc}") from exc
            Image.fromarray(strip).crop(box).save(out / f"p{i:02d}.png")
            boxes.append(box)
        return {"file": src.name, "product": "libreoffice", "status": "ok", "pages": pages, "zoom": ZOOM,
                "px_per_pt": round(views[0].k * 20, 2), "captures": len(views), "boxes": boxes}
    finally:
        job(tmp, op="close", path=str(staged))


def main() -> None:
    """Capture each input and write <stem>/ui/status.json."""
    out_dir, *files = sys.argv[1:]
    shutil.copyfile(Path(__file__).with_name("lo_macro.py"), PROFILE / "Scripts/python/benchui.py")
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        spell = job(tmp, op="spell", path=t, on=False)["spell_was"]  # the red underline is an editor mark
        for f in map(Path, files):
            dest = Path(out_dir) / f.stem
            try:
                status = shoot(f.resolve(), dest, tmp)
            except Exception as exc:  # noqa: BLE001 - every failure is a recorded result
                status = {"file": f.name, "product": "libreoffice", "status": "failed", "error": str(exc)[:300]}
            (dest / "ui").mkdir(parents=True, exist_ok=True)
            (dest / "ui/status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n")
            print(json.dumps({k: v for k, v in status.items() if k != "boxes"}, ensure_ascii=False), flush=True)
        job(tmp, op="spell", path=t, on=spell)


if __name__ == "__main__":
    main()
