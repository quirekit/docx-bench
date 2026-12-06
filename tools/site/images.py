"""Compress the screenshots the site shows into WebP under the site's img/ folder.

Sources stay in results/ and are never committed; the site keeps only scaled copies. Each copy is written once
and reused while it is newer than its source, so a rebuild converts only what changed.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageChops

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
    # Only dark ink counts as content, so light page frames do not hold the margins open.
    ink = np.asarray(im.convert("L")) < 185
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
