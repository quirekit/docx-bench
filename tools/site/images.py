"""Compress the screenshots the site shows into WebP under the site's img/ folder.

Sources stay in results/ and are never committed; the site keeps only scaled copies. Each copy is written once
and reused while it is newer than its source, so a rebuild converts only what changed.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw

PAGE_WIDTH = 900
# Categories whose probes are about the page itself (margins, sections, headers), shown as whole pages.
WHOLE_PAGE = {"C05", "C06"}
SHOT_WIDTH = 1280


def content_box(im: Image.Image, background: tuple[int, int, int], tolerance: int) -> tuple | None:
    """Bounding box of pixels that differ from a background colour.

    @param im RGB image.
    @param background Colour treated as empty.
    @param tolerance Largest per-channel difference still counted as background.
    @returns (left, top, right, bottom), or None when everything is background.
    """
    diff = ImageChops.difference(im, Image.new("RGB", im.size, background)).convert("L")
    return diff.point(lambda v: 255 if v > tolerance else 0).getbbox()


def span(counts: np.ndarray) -> tuple[int, int]:
    """Extent of the content along one axis, ignoring small isolated marks such as crop marks in the page corners.

    Ink is split into runs separated by blank gaps; runs holding under 2% of the ink are dropped.

    @param counts Ink pixels per row or per column.
    @returns First and one-past-last index of the kept content.
    """
    idx = np.flatnonzero(counts)
    gap = max(24, len(counts) // 40)
    breaks = np.flatnonzero(np.diff(idx) > gap)
    starts = np.r_[idx[0], idx[breaks + 1]]
    ends = np.r_[idx[breaks], idx[-1]]
    total = counts.sum()
    kept = [(a, b) for a, b in zip(starts, ends) if counts[a:b + 1].sum() >= 0.02 * total] or [(idx[0], idx[-1])]
    return int(kept[0][0]), int(kept[-1][1]) + 1


def trim(im: Image.Image, margin: int = 40) -> Image.Image:
    """Cut the canvas around a page and the blank margins inside it, so the content reads larger.

    Screenshots of web editors show the page on a grey canvas: the canvas colour is taken from the corner and cut
    first, then the page's own white margins.

    @param im RGB page image.
    @param margin Pixels kept around the content.
    @returns The cropped image; unchanged when nothing is found.
    """
    corner = im.getpixel((2, 2))
    if max(corner) - min(corner) < 12 and min(corner) < 245:
        box = content_box(im, corner, 10)
        if box:
            im = im.crop(box)
    # Only dark ink counts as content, so light page frames and Word's corner marks (grey 170) do not hold the
    # margins open.
    ink = np.asarray(im.convert("L")) < 160
    # A line across almost the whole image is a page frame drawn by the editor (LibreOffice), not content.
    ink[:, ink.mean(axis=0) > 0.9] = False
    ink[ink.mean(axis=1) > 0.9, :] = False
    if not ink.any():
        return im
    top, bottom = span(ink.sum(axis=1))
    left, right = span(ink.sum(axis=0))
    return im.crop((max(0, left - margin), max(0, top - margin), min(im.width, right + margin), min(im.height, bottom + margin)))


def webp(src: Path, dst: Path, width: int, quality: int = 72, crop: bool = False) -> tuple[int, int]:
    """Write a scaled WebP copy of an image.

    @param src Source PNG or JPEG.
    @param dst Target .webp path.
    @param width Maximum width in pixels.
    @param quality WebP quality.
    @param crop Cut the blank margins of a page.
    @returns Width and height of the copy.
    """
    if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime:
        with Image.open(dst) as im:
            return im.size
    with Image.open(src) as im:
        im = im.convert("RGB")
        if crop:
            im = trim(im)
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, "WEBP", quality=quality, method=6)
        return im.size


# Result folders whose pages/ hold pages rasterised from the product's PDF output. Display is judged and shown only
# from editor screenshots, so these products' pages come from ui/ alone; the other products' pages/ already are
# screenshots of their editors.
PDF_PAGES = {"word", "wps", "libreoffice", "euro-office", "wordcraft"}


def display_page(folder: Path, stem: str) -> Path | None:
    """The editor screenshot of one page, as display is judged on.

    @param folder Result folder of one product and file, e.g. results/<round>/wps/C01-字符格式.
    @param stem Page name such as p03.
    @returns The path, or None.
    """
    shot = find(folder / "ui", stem)
    if shot and folder.parent.name == "kdocs":
        return kdocs_crop(shot)
    if shot or folder.parent.name in PDF_PAGES:
        return shot
    return find(folder / "pages", stem)


def runs(mask: np.ndarray) -> list[tuple[int, int]]:
    """@returns (start, end) of each run of True."""
    edges = np.flatnonzero(np.diff(np.concatenate(([0], mask.astype(int), [0]))))
    return list(zip(edges[::2], edges[1::2]))


def kdocs_crop(shot: Path) -> Path:
    """The page of a 金山文档 browser screenshot without the browser and editor chrome.

    The sheet's columns are those not filled with the grey canvas (238); its rows run from the first long stretch whose outer strips
    are blank (below the toolbars) to the last one whose left strip is blank (above the status bar). Crops are
    cached in results/<round>/blind/ui-pages/kdocs-page/<file>/.

    @param shot Screenshot results/<round>/kdocs/<file>/ui/pNN.*.
    @returns The cropped PNG.
    """
    target = shot.parents[3] / "blind/ui-pages/kdocs-page" / shot.parents[1].name / f"{shot.stem}.png"
    if not target.exists() or target.stat().st_mtime < shot.stat().st_mtime:
        target.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(shot).convert("RGB")
        a = np.asarray(im.convert("L")).astype(int)
        canvas = np.abs(a[a.shape[0] // 4: 3 * a.shape[0] // 4] - 238) <= 3
        x0, x1 = max(runs(canvas.mean(axis=0) < 0.5), key=lambda r: r[1] - r[0], default=(0, 0))
        if x1 - x0 > im.width // 2:
            im, a = im.crop((x0, 0, x1, im.height)), a[:, x0:x1]
        edge = max(8, im.width // 12)
        left = (a[:, :edge] > 245).all(axis=1)
        top = [r for r in runs(left & (a[:, -edge:] > 245).all(axis=1)) if r[1] - r[0] > 20]
        bottom = [r for r in runs(left) if r[1] - r[0] > 20]
        y0, y1 = (top[0][0], bottom[-1][1]) if top and bottom else (0, 0)
        if y1 - y0 > im.height // 2:
            im = im.crop((0, y0, im.width, y1))
            # the assistant button floats over the bottom right corner of the sheet
            ImageDraw.Draw(im).rectangle((im.width - edge, im.height - 2 * edge, im.width, im.height), fill="white")
        im.save(target)
    return target


def find(folder: Path, stem: str) -> Path | None:
    """An image by stem in any of the formats the runners wrote.

    @param folder Folder.
    @param stem File name without extension.
    @returns The path, or None.
    """
    for ext in (".png", ".jpg", ".jpeg"):
        if (folder / f"{stem}{ext}").exists():
            return folder / f"{stem}{ext}"
    return None
