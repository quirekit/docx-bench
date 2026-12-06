"""Draw the 1200×630 social preview image: the title and a bar of every product's total score."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from .data import PRODUCTS, Round

FONT = "/System/Library/Fonts/Hiragino Sans GB.ttc"
INK, MUTED, BRAND, TRACK = (23, 27, 38), (102, 110, 128), (75, 103, 242), (232, 236, 246)


def og_image(rnd: Round, target: Path, lang: str = "zh") -> None:
    """Write the preview image.

    @param rnd Round.
    @param target PNG path.
    @param lang zh or en.
    """
    en = lang == "en"
    names = {"wps": "WPS Office (desktop)", "kdocs": "WPS Office (web)"} if en else {}
    s = rnd.scores["products"]
    rows = sorted((p for p in PRODUCTS if s.get(p.id, {}).get("总分") is not None), key=lambda p: -s[p.id]["总分"])
    im = Image.new("RGB", (1200, 630), "white")
    d = ImageDraw.Draw(im)
    big, mid, small = (ImageFont.truetype(FONT, n) for n in (46, 24, 19))
    d.text((60, 44), "DOCX Compatibility Benchmark 2026-12" if en else "DOCX 兼容性测评 2026-12", font=big, fill=INK)
    d.text((60, 108), "121 Word features × 13 editors · display : editing : round trip = 5 : 3 : 2" if en else "121 个 Word 特性 × 13 款编辑器 · 显示 : 编辑 : 往返 = 5 : 3 : 2", font=mid, fill=MUTED)
    top, step = 158, 32
    for i, p in enumerate(rows):
        y = top + i * step
        v = s[p.id]["总分"]
        d.text((60, y + 4), names.get(p.id, p.name), font=small, fill=INK)
        d.rounded_rectangle((300, y + 8, 1060, y + 26), 4, fill=TRACK)
        d.rounded_rectangle((300, y + 8, 300 + 760 * v / 100, y + 26), 4, fill=BRAND)
        d.text((1074, y + 4), f"{v:.1f}", font=small, fill=INK)
    d.text((60, 600), "Tested 2026-12-05/06 · quirekit.github.io/docx-bench/en/" if en else "测试时间 2026-12-05 至 06 · quirekit.github.io/docx-bench", font=small, fill=MUTED)
    target.parent.mkdir(parents=True, exist_ok=True)
    im.save(target, optimize=True)
