"""Shared helpers for editor-UI page screenshots: window lookup, native-pixel capture and page detection."""
from __future__ import annotations

import re
import subprocess
import time
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
WINLIST = HERE / "winlist"  # built from winlist.swift on first use
BG = 236  # gray canvas around the pages in Word, LibreOffice and the ONLYOFFICE-based editors (light appearance)


def window_id(owner: str, title: str) -> int:
    """@returns The CGWindowID of the on-screen window of owner whose title starts with title."""
    if not WINLIST.exists():
        subprocess.run(["swiftc", "-O", str(HERE / "winlist.swift"), "-o", str(WINLIST)], check=True)
    for line in subprocess.run([str(WINLIST), owner], capture_output=True, text=True).stdout.splitlines():
        wid, _, name, _, onscreen, _ = line.split("\t")
        if name.startswith(title) and onscreen == "on=true":
            return int(wid)
    raise RuntimeError(f"找不到窗口 {title}")


def window_bounds(owner: str, wid: int) -> tuple[int, int, int, int]:
    """@returns (x, y, width, height) of a window in global points."""
    for line in subprocess.run([str(WINLIST), owner], capture_output=True, text=True).stdout.splitlines():
        cols = line.split("\t")
        if int(cols[0]) == wid:
            return tuple(int(float(v)) for v in cols[5].split(","))
    raise RuntimeError(f"找不到窗口 {wid}")


def capture(wid: int, path: Path) -> np.ndarray:
    """Capture a window at native pixels until two captures agree (pictures and charts are painted late).

    @returns The capture as an RGB array.
    """
    last = None
    for _ in range(8):
        time.sleep(1.2)
        subprocess.run(["screencapture", "-x", "-o", "-l", str(wid), str(path)], check=True)
        a = np.asarray(Image.open(path).convert("RGB"))
        if last is not None and a.shape == last.shape and np.array_equal(a, last):
            return a
        last = a
    return last


def is_bg(a: np.ndarray) -> np.ndarray:
    """@returns Mask of canvas-gray pixels."""
    return np.abs(a.astype(int) - BG).max(axis=-1) <= 2


def last_page_height(src: Path, px_per_pt: float) -> int:
    """@returns Height in capture pixels of the pages in the document's last section (body sectPr)."""
    with zipfile.ZipFile(src) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    sect = xml[xml.rindex("<w:sectPr"):]
    return round(int(re.search(r'<w:pgSz[^>]*w:h="(\d+)"', sect).group(1)) / 20 * px_per_pt)


def page_runs(a: np.ndarray, top: int, bottom: int, margin: tuple[int, int] = (40, 60)) -> list[tuple[int, int]]:
    """Vertical runs of rows that are not plain canvas, between top and bottom.

    @param margin Columns left out on the left and right (window edge, overlay scroll bar).
    """
    bg = is_bg(a[:, margin[0]:a.shape[1] - margin[1]])
    rows = list(~(bg.mean(axis=1) > 0.995)) + [False]
    runs, start = [], None
    for y in range(top, bottom + 1):
        r = rows[y] if y < bottom else False
        if r and start is None:
            start = y
        elif not r and start is not None:
            runs.append((start, y))
            start = None
    return runs


def page_box(a: np.ndarray, top: int, bottom: int, last_height: int | None = None,
             margin: tuple[int, int] = (40, 60)) -> tuple[int, int, int, int]:
    """Locate the whole page inside the document view [top, bottom), with anything drawn beside it (balloons).

    @param last_height For the last page: an editor cannot scroll past the document end, so the page may reach the
        view bottom with no canvas below; it is accepted when it is this tall.
    @returns (left, top, right, bottom), exclusive right and bottom.
    """
    runs = page_runs(a, top, bottom, margin)
    # Whole pages only: canvas above and below inside the view; slivers of the neighbouring pages are skipped.
    whole = [(y0, y1) for y0, y1 in runs if y0 - top >= 8 and y1 < bottom and y1 - y0 > 600]
    if not whole and last_height:
        whole = [(y0, min(y1, y0 + last_height)) for y0, y1 in runs
                 if y0 - top >= 8 and y1 - y0 >= last_height - 12]
    if not whole:
        raise RuntimeError("视图内没有完整页面")
    y0, y1 = max(whole, key=lambda r: r[1] - r[0])
    return trim_box(a, y0, y1, margin)


def trim_box(a: np.ndarray, y0: int, y1: int, margin: tuple[int, int] = (40, 60)) -> tuple[int, int, int, int]:
    """Horizontal extent of a page run, and its rows cut to the page edge.

    Rows drawn in the gap next to the page (LibreOffice's dashed page-style marker) belong to the run but not to the
    page: a page row is not canvas just inside the page's left edge.
    @returns (left, top, right, bottom), exclusive right and bottom.
    """
    bg = is_bg(a[:, margin[0]:a.shape[1] - margin[1]])
    mid = (y0 + y1) // 2
    cols = np.where(~bg[max(y0, mid - 200):min(y1, mid + 200)].all(axis=0))[0]
    left = int(cols.min())
    inside = bg[y0:y1, left + 3:left + 40].mean(axis=1) < 0.2
    rows = np.where(inside)[0]
    y0, y1 = y0 + int(rows.min()), y0 + int(rows.max()) + 1
    cols = np.where(~bg[y0:y1].all(axis=0))[0] + margin[0]
    return int(cols.min()), y0, int(cols.max()) + 1, y1
