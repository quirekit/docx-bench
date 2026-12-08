"""Blind judging materials for the display dimension (JUDGING.zh-CN.md, 盲评).

python3 tools/judge/blind.py prepare <results-dir> [--exclude C12] [--products a,b,...]
python3 tools/judge/blind.py reveal  <results-dir>

prepare writes <results-dir>/blind/pack/ (what judges see: no product names) and
<results-dir>/blind/sealed/key.json (letter -> product per probe, opened only by reveal).
Each probe gets its own random order. Rerunning prepare rebuilds the pack with a fresh order;
OCR results are cached per page file (size + mtime), so only re-rendered products are read again.

reveal reads <results-dir>/blind/judgments/{judge-1,judge-2,arbiter}.csv and writes
<results-dir>/blind/revealed.csv with the consensus grade per probe and product.
--pack NAME builds or reads a supplementary pack (blind/NAME, sealed/key-NAME.json, judgments-NAME/,
revealed-NAME.csv), used to re-judge some products separately.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import secrets
import shutil
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FONT = ImageFont.truetype("/System/Library/Fonts/Hiragino Sans GB.ttc", 30)

# Verdict product name -> (folder, subfolder, kind). Display follows METHODOLOGY 3.5: every product is judged on
# screenshots of its editor, never on its PDF output. ONLYOFFICE is the Docs web editor; the desktop editors' page
# screenshots are in ui/, the web editors' in pages/.
PAGE_DIRS = {
    "classic": ("classic", "pages", "pages"),
    "euro-office": ("euro-office", "ui", "pages"),
    "docx-editor": ("docx-editor", "pages", "pages"),
    "genoffice": ("genoffice", "pages", "pages"),
    "jitword": ("jitword", "pages", "pages"),
    "kdocs": ("kdocs", "ui", "kdocs-ui"),
    "libreoffice": ("libreoffice", "ui", "pages"),
    "mroffice": ("mroffice", "pages", "pages"),
    "officecli": ("officecli", "pages", "pages"),
    "onlyoffice": ("onlyoffice-web", "pages", "pages"),
    "univer": ("univer", "pages", "pages"),
    "wordcraft": ("wordcraft", "ui", "pages"),
    "wps": ("wps", "ui", "wps-ui"),
}
UI_PAGE = re.compile(r"^p\d+\.(png|jpg)$")  # editor screenshots; zoomed extras such as p03-200.jpg are left out
# Categories judged in the product UI (C12 review marks) have only UI screenshots, which show the product's chrome.
DEFAULT_EXCLUDE = ("C12",)
FULL_PAGE = ("C05", "C06")  # page setup and headers/footers: judged on whole pages
WIDTH = 900  # every page segment is scaled to this width
GRADES = ("正确", "偏差", "错误", "缺失", "待复核")
PROBE_RE = re.compile(r"[Cc]([0-9OoIl]{2})[-–—]?([0-9OoIl]{2})")
LOOSE_RE = re.compile(r"[06G(|\\]?([0-9OoIl]{2})[-–—]([0-9OoIl]{2})")  # the leading C misread or dropped


def catalog() -> list[dict]:
    """@returns Catalog categories with their probes."""
    return yaml.safe_load((ROOT / "documents/probes/catalog.yaml").read_text())["categories"]


def normalize(token: str) -> str | None:
    """Map an OCR token to a probe id, fixing the usual O/0 and l/1 confusions.

    @param token OCR word.
    @returns Probe id like C07-02, or None.
    """
    m = PROBE_RE.search(token) or LOOSE_RE.fullmatch(token)
    if not m:
        return None
    fix = str.maketrans("OoIl", "0011")
    return f"C{m.group(1).translate(fix)}-{m.group(2).translate(fix)}"


def ocr(page: Path) -> list[tuple[str, float]]:
    """Read the words on a page that may be probe headings.

    @param page Page image.
    @returns (raw word, vertical position as a fraction of page height), top to bottom.
    """
    im = Image.open(page).convert("L")
    hits = []
    # Two passes at different scales: each one misses some headings the other reads.
    for scale in sorted({1, max(1, round(1800 / im.width))}):
        with tempfile.NamedTemporaryFile(suffix=".png") as tmp:
            im.resize((im.width * scale, im.height * scale)).save(tmp.name)
            out = subprocess.run(["tesseract", tmp.name, "-", "--psm", "3", "tsv"], capture_output=True, text=True).stdout
        for line in out.splitlines()[1:]:
            cols = line.split("\t")
            if len(cols) == 12 and any(ch.isdigit() for ch in cols[11]):
                hits.append((cols[11], int(cols[7]) / (im.height * scale)))
    return sorted(hits, key=lambda h: h[1])


class OcrCache:
    """Raw OCR words per page file, keyed by path, size and mtime."""

    def __init__(self, path: Path):
        self.path = path
        self.data = json.loads(path.read_text()) if path.exists() else {}

    def get_many(self, pages: list[Path]) -> dict[Path, list[tuple[str, float]]]:
        """OCR pages not cached yet, in parallel.

        @param pages Page images.
        @returns Headings by page.
        """
        key = lambda p: f"{p}|{p.stat().st_size}|{p.stat().st_mtime_ns}"
        todo = [p for p in pages if key(p) not in self.data]
        with ThreadPoolExecutor(12) as pool:
            for p, hits in zip(todo, pool.map(ocr, todo)):
                self.data[key(p)] = hits
        self.path.write_text(json.dumps(self.data, ensure_ascii=False))
        out = {}
        for p in pages:
            found: dict[str, float] = {}
            for word, y in self.data[key(p)]:
                if (pid := normalize(word)) and (pid not in found or y < found[pid]):
                    found[pid] = y
            out[p] = sorted(found.items(), key=lambda h: h[1])
        return out


def _runs(mask) -> list[tuple[int, int, int]]:
    """@returns (length, start, end) of each run of True."""
    runs, start = [], None
    for i, v in enumerate(list(mask) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            runs.append((i - start, start, i))
            start = None
    return runs


def kdocs_page(im: Image.Image) -> Image.Image:
    """Cut the page out of a 金山文档 editor screenshot: the white sheet on the gray canvas, without toolbar or status bar.

    @param im Screenshot.
    @returns Page area.
    """
    a = np.asarray(im.convert("RGB")).astype(int)
    gray = (np.abs(a - 238).max(axis=2) <= 6)
    band = gray[a.shape[0] // 4: 3 * a.shape[0] // 4]
    page_cols = band.mean(axis=0) < 0.05
    runs, start = [], None
    for x, v in enumerate(list(page_cols) + [False]):
        if v and start is None:
            start = x
        elif not v and start is not None:
            runs.append((x - start, start, x))
            start = None
    _, x0, x1 = max(runs)
    rows = gray[:, x0:x1].mean(axis=1) > 0.6  # gray rows separate toolbar, page and status bar
    # Thin gray lines inside the page (a heading rule) are not separators.
    for y0_, y1_ in [(y, y + n) for n, y, _ in _runs(rows)]:
        if y1_ - y0_ < 4:
            rows[y0_:y1_] = False
    runs, start = [], None
    for y, v in enumerate(list(~rows) + [False]):
        if v and start is None:
            start = y
        elif not v and start is not None:
            runs.append((y - start, start, y))
            start = None
    _, y0, y1 = max(runs)
    return im.crop((x0, y0, x1, y1))


def wps_page(im: Image.Image) -> Image.Image:
    """Blank the left page margin of a WPS editor screenshot, where the paragraph drag handle is drawn.

    @param im Screenshot of one page.
    @returns Page without the handle.
    """
    im = im.convert("RGB")
    ImageDraw.Draw(im).rectangle((0, 0, round(0.075 * im.width), im.height), fill="white")
    return im


def source_pages(results: Path, product: str, stem: str) -> list[Path]:
    """Page images of a product for one file, with editor chrome removed from screenshots.

    @param results Round directory.
    @param product Verdict product name.
    @param stem Document file stem.
    @returns Page image paths in page order.
    """
    folder, sub, kind = PAGE_DIRS[product]
    src = results / folder / stem / sub
    if not src.exists():
        return []
    files = sorted((f for f in src.iterdir() if UI_PAGE.match(f.name)), key=lambda f: int(re.sub(r"\D", "", f.stem)))
    if kind == "pages":
        return files
    out_dir = results / "blind/ui-pages" / product / stem
    out_dir.mkdir(parents=True, exist_ok=True)
    out = []
    for f in files:
        target = out_dir / f"{f.stem}.png"
        if not target.exists() or target.stat().st_mtime < f.stat().st_mtime:
            im = Image.open(f).convert("RGB")
            (kdocs_page if kind == "kdocs-ui" else wps_page)(im).save(target)
        out.append(target)
    return out


def trim_chrome(im: Image.Image) -> Image.Image:
    """Cut a uniform non-white border (viewer background around the page) so only the page remains.

    @param im Page image.
    @returns Page content area.
    """
    a = np.asarray(im.convert("RGB")).astype(int)
    corner = a[0, 0]
    if corner.min() > 245:
        return im
    differs = (np.abs(a - corner).sum(axis=2) > 24)
    rows, cols = np.where(differs.any(axis=1))[0], np.where(differs.any(axis=0))[0]
    if not len(rows) or not len(cols):
        return im
    return im.crop((cols[0], rows[0], cols[-1] + 1, rows[-1] + 1))


def ink_box(im: Image.Image, pad: int = 24) -> tuple[int, int, int, int] | None:
    """Bounding box of dark ink. Light gray marks (editor crop marks, page frames) do not count.

    @param im Image.
    @param pad Margin kept around the ink.
    @returns (left, top, right, bottom) or None for a blank image.
    """
    dark = np.asarray(im.convert("L")) < 160
    rows, cols = np.where(dark.any(axis=1))[0], np.where(dark.any(axis=0))[0]
    if not len(rows):
        return None
    return (max(0, cols[0] - pad), max(0, rows[0] - pad), min(im.width, cols[-1] + pad + 1),
            min(im.height, rows[-1] + pad + 1))


def locate(probe: str, order: list[str], pages: list[Path], heads: dict) -> tuple[list[tuple[Path, float, float]], str]:
    """Find the pages (and vertical bounds) a probe occupies, from its heading to the next probe's heading.

    When OCR misses the heading, the probe is placed between the previous and next probes' headings.

    @param probe Probe id.
    @param order Probe ids of the file in order.
    @param pages Page images of the file.
    @param heads Headings per page.
    @returns ([(page, top, bottom)] with fractions of page height, "标题" | "推断" | "").
    """
    if not pages:
        return [], ""
    marks = [(i, y, pid) for i, p in enumerate(pages) for pid, y in heads[p]]
    pos = order.index(probe)
    start = next(((i, y) for i, y, pid in marks if pid == probe), None)
    how = "标题"
    if start is None:
        how = "推断"
        earlier = set(order[:pos])
        prev = max(((i, y) for i, y, pid in marks if pid in earlier), default=None)
        nxt = min(((i, y) for i, y, pid in marks if pid in set(order[pos + 1:]) and (prev is None or (i, y) > prev)),
                  default=None)
        if prev is None:
            start = (0, 0.0)
        elif nxt is not None and nxt[0] >= prev[0] + 2:
            start = (prev[0] + 1, 0.0)  # one probe per page: the page between the neighbours
        else:
            start = (prev[0], prev[1] + 0.02)
    later = set(order[pos + 1:])
    end = next(((i, y) for i, y, pid in marks if pid in later and (i, y) > start), None)
    last = end[0] if end else len(pages) - 1
    if end and end[0] > start[0] and end[1] < 0.15:
        last -= 1  # next probe starts at the top of a new page
    spans = []
    for i in range(start[0], last + 1):
        others_above = i == start[0] and (how == "推断" and start[1] > 0
                                          or any(y < start[1] for pid, y in heads[pages[i]] if pid != probe))
        top = max(0.0, start[1] - 0.015) if others_above else 0.0
        bottom = end[1] - 0.005 if end and i == end[0] else 1.0
        spans.append((pages[i], top, bottom))
    return spans, how


def segment(spans: list[tuple[Path, float, float]], full_page: bool = False) -> Image.Image | None:
    """Stack a probe's page pieces into one image, each piece with a thin separator.

    @param spans (page, top, bottom).
    @param full_page Keep whole pages: page-level features (borders, line numbers, vertical alignment) live in the margins.
    @returns Stacked image or None when there are no pages.
    """
    pieces = []
    for page, top, bottom in spans:
        im = trim_chrome(Image.open(page).convert("RGB"))
        # Shave the page edge, where only frames and crop marks of the viewer live.
        e = round((0.005 if full_page else 0.02) * min(im.width, im.height))
        im = im.crop((e, e, im.width - e, im.height - e))
        im = im.resize((WIDTH, round(im.height * WIDTH / im.width)))
        piece = im.crop((0, round(top * im.height), WIDTH, round(bottom * im.height)))
        if piece.height > 4:
            pieces.append(piece)
    if not pieces:
        return None
    boxes = [ink_box(p) for p in pieces]
    if any(boxes) and not full_page:
        left = min(b[0] for b in boxes if b)
        right = max(b[2] for b in boxes if b)
        pieces = [p.crop((left, 0, right, p.height)) for p in pieces]
        if boxes[0]:
            pieces[0] = pieces[0].crop((0, boxes[0][1], pieces[0].width, pieces[0].height))
        if boxes[-1]:
            last = boxes[-1][3] - (boxes[0][1] if len(pieces) == 1 and boxes[0] else 0)
            pieces[-1] = pieces[-1].crop((0, 0, pieces[-1].width, last))
    out = Image.new("RGB", (pieces[0].width, sum(p.height for p in pieces) + 12 * (len(pieces) - 1)), (150, 150, 150))
    y = 0
    for p in pieces:
        out.paste(p, (0, y))
        y += p.height + 12
    return out


def placeholder(text: str) -> Image.Image:
    """@returns A gray cell with a note, for products without pages."""
    im = Image.new("RGB", (WIDTH, 300), (225, 225, 225))
    ImageDraw.Draw(im).text((30, 130), text, fill="black", font=FONT)
    return im


def sheet(cells: list[tuple[str, Image.Image]], path: Path, cols: int = 4, cell: int = 620) -> None:
    """Lay labelled cells out in a grid, all scaled by the same factor so sizes stay comparable.

    @param cells (label, image).
    @param path Output file.
    @param cols Cells per row.
    @param cell Cell width in pixels.
    """
    k = cell / max(im.width for _, im in cells)
    scaled = [(label, im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))))) for label, im in cells]
    rows = [scaled[i:i + cols] for i in range(0, len(scaled), cols)]
    heights = [max(im.height for _, im in r) + 44 for r in rows]
    out = Image.new("RGB", (cols * (cell + 16), sum(heights) + 12 * len(rows)), "white")
    draw = ImageDraw.Draw(out)
    y = 0
    for r, h in zip(rows, heights):
        for c, (label, im) in enumerate(r):
            x = c * (cell + 16)
            draw.text((x + 6, y + 4), label, fill=(200, 0, 0), font=FONT)
            out.paste(im, (x, y + 44))
            draw.rectangle((x, y + 44, x + im.width - 1, y + 44 + im.height - 1), outline=(60, 60, 60), width=2)
        y += h + 12
    out.save(path)


def key_path(blind: Path, pack: str) -> Path:
    """@returns The sealed key of a pack."""
    return blind / "sealed" / ("key.json" if pack == "pack" else f"key-{pack}.json")


def judgments_dir(blind: Path, pack: str) -> Path:
    """@returns Where the answer sheets of a pack go."""
    return blind / ("judgments" if pack == "pack" else f"judgments-{pack}")


def prepare(results: Path, exclude: tuple[str, ...], products: list[str], pack_name: str, first: str) -> None:
    """Build the blind pack and the sealed key.

    @param results Round directory.
    @param exclude Category ids left out.
    @param products Verdict product names to include.
    @param pack_name Pack folder under blind/; a supplementary pack re-judges some products separately.
    @param first First letter used for products.
    """
    blind = results / "blind"
    pack, sealed = blind / pack_name, blind / "sealed"
    key_file = key_path(blind, pack_name)
    if key_file.exists():
        # Keep the previous round intact: its answers only make sense with its own key.
        archive = blind / "archive" / f"{time.strftime('%Y%m%d-%H%M%S')}-{pack_name}"
        archive.mkdir(parents=True)
        suffix = "" if pack_name == "pack" else f"-{pack_name}"
        for item in (pack, key_file, judgments_dir(blind, pack_name), blind / f"revealed{suffix}.csv",
                     blind / f"pending-arbitration{suffix}.csv", blind / f"diff{suffix}.csv"):
            if item.exists():
                shutil.move(str(item), archive / item.name)
        print(f"上一轮材料、封存表与答卷已归档到 {archive}")
    shutil.rmtree(pack, ignore_errors=True)
    (pack / "probes").mkdir(parents=True)
    sealed.mkdir(parents=True, exist_ok=True)
    cache = OcrCache(blind / "ocr-cache.json")
    rng = secrets.SystemRandom()
    key, index, unlocated = {}, [], []
    letters = [chr(ord(first) + i) for i in range(len(products))]
    for cat in catalog():
        if cat["id"] in exclude:
            continue
        stem = f"{cat['id']}-{cat['name']}"
        order = [p["id"] for p in cat["probes"]]
        pages = {"word": sorted((results / "word" / stem / "ui").glob("p*.png"))}
        pages |= {p: source_pages(results, p, stem) for p in products}
        heads = cache.get_many([p for ps in pages.values() for p in ps])
        for probe in cat["probes"]:
            pid = probe["id"]
            folder = pack / "probes" / pid
            folder.mkdir()
            ref_spans, how = locate(pid, order, pages["word"], heads)
            if how != "标题":
                raise SystemExit(f"Word 参考页上找不到 {pid} 的标题")
            full = cat["id"] in FULL_PAGE
            ref = segment(ref_spans, full)
            ref.save(folder / "ref.png")
            shuffled = products[:]
            rng.shuffle(shuffled)
            key[pid] = dict(zip(letters, shuffled))
            cells, notes = [("Word 参考", ref)], {}
            for letter, product in key[pid].items():
                spans, how = locate(pid, order, pages[product], heads)
                if not pages[product]:
                    im, notes[letter] = placeholder("该产品没有产出此文件的页面"), "无页面"
                else:
                    keep = len(ref_spans) + 2
                    if len(spans) > keep:
                        notes[letter] = f"从探针标题到下一个探针标题共 {len(spans)} 页，只给出前 {keep} 页"
                        spans = spans[:keep]
                    im = segment(spans, full)
                    if how == "推断":
                        notes[letter] = (notes[letter] + "；" if letter in notes else "") + "未识别到探针标题，按前后探针位置截取，可能多含或少含相邻内容，请按标题核对"
                        unlocated.append((pid, product))
                im.save(folder / f"{letter}.png")
                cells.append((letter, im))
            sheet(cells, folder / "overview.png")
            index.append({"探针": pid, "名称": probe["name"], "判定要点": probe.get("check", ""), "文件": f"{stem}.docx",
                          "字母": list(key[pid]), "备注": notes,
                          "总览图": f"probes/{pid}/overview.png", "参考图": f"probes/{pid}/ref.png",
                          "产品图": {l: f"probes/{pid}/{l}.png" for l in key[pid]}})
    shutil.copy(Path(__file__).with_name("brief.zh-CN.md"), pack / "README.zh-CN.md")
    (pack / "probes.json").write_text(json.dumps(index, ensure_ascii=False, indent=1))
    with (pack / "answer-template.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["探针", "字母", "显示", "说明"])
        for item in index:
            for letter in item["字母"]:
                w.writerow([item["探针"], letter, "", ""])
    key_path(blind, pack_name).write_text(json.dumps({"products": products, "key": key, "unlocated": unlocated},
                                                ensure_ascii=False, indent=1))
    print(f"{len(index)} 个探针，{len(products)} 个产品；未定位 {len(unlocated)} 处")
    for pid, product in unlocated:
        print("  未定位", pid, product)


def read_judgment(path: Path) -> dict[tuple[str, str], tuple[str, str]]:
    """@returns (probe, letter) -> (grade, note) from a judge's sheet."""
    out = {}
    for row in csv.DictReader(path.open(encoding="utf-8-sig")):
        grade = (row.get("显示") or "").strip()
        if grade and grade not in GRADES:
            raise SystemExit(f"{path}: {row['探针']} {row['字母']} 的等级“{grade}”不在 {GRADES} 中")
        out[(row["探针"].strip(), row["字母"].strip())] = (grade, (row.get("说明") or "").strip())
    return out


def reveal(results: Path, pack: str) -> None:
    """Combine two judges (and the arbiter on disagreements), then map letters back to products.

    @param results Round directory.
    """
    blind = results / "blind"
    key = json.loads(key_path(blind, pack).read_text())["key"]
    jd = judgments_dir(blind, pack)
    j1, j2 = (read_judgment(jd / f"judge-{n}.csv") for n in (1, 2))
    arb_path = jd / "arbiter.csv"
    arb = read_judgment(arb_path) if arb_path.exists() else {}
    rows, pending = [], []
    for pid, letters in key.items():
        for letter, product in letters.items():
            a, b = j1.get((pid, letter), ("", "")), j2.get((pid, letter), ("", ""))
            if a[0] == b[0]:
                final, source = a[0], "一致"
            elif (pid, letter) in arb and arb[(pid, letter)][0]:
                final, source = arb[(pid, letter)][0], "裁定"
            else:
                final, source = "", "待裁定"
                pending.append((pid, letter))
            rows.append([pid, product, letter, a[0], b[0], arb.get((pid, letter), ("", ""))[0], final, source,
                         a[1], b[1], arb.get((pid, letter), ("", ""))[1]])
    suffix = "" if pack == "pack" else f"-{pack}"
    with (blind / f"revealed{suffix}.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["探针", "产品", "字母", "判卷人1", "判卷人2", "裁定", "盲评", "来源", "说明1", "说明2", "裁定说明"])
        w.writerows(rows)
    with (blind / f"pending-arbitration{suffix}.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["探针", "字母", "判卷人1", "说明1", "判卷人2", "说明2", "显示", "说明"])
        for pid, letter in pending:
            w.writerow([pid, letter, *j1.get((pid, letter), ("", "")), *j2.get((pid, letter), ("", "")), "", ""])
    print(f"揭晓 {len(rows)} 条；待裁定 {len(pending)} 条 -> blind/pending-arbitration{suffix}.csv")


def disagreements(results: Path, pack: str) -> None:
    """Write the letter-only disagreement list for the arbiter (no product names).

    @param results Round directory.
    """
    blind = results / "blind"
    key = json.loads(key_path(blind, pack).read_text())["key"]
    jd = judgments_dir(blind, pack)
    j1, j2 = (read_judgment(jd / f"judge-{n}.csv") for n in (1, 2))
    out = blind / pack / "arbitration.csv"
    n = 0
    with out.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["探针", "字母", "判卷人1", "说明1", "判卷人2", "说明2", "显示", "说明"])
        for pid, letters in key.items():
            for letter in letters:
                a, b = j1.get((pid, letter), ("", "")), j2.get((pid, letter), ("", ""))
                if a[0] != b[0]:
                    w.writerow([pid, letter, *a, *b, "", ""])
                    n += 1
    print(f"{n} 条分歧 -> {out}")


def main() -> None:
    """Command line entry."""
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["prepare", "disagreements", "reveal"])
    ap.add_argument("results", type=Path)
    ap.add_argument("--exclude", default=",".join(DEFAULT_EXCLUDE), help="不参加盲评的类别，逗号分隔")
    ap.add_argument("--products", default=",".join(PAGE_DIRS), help="参加盲评的产品，逗号分隔")
    ap.add_argument("--pack", default="pack", help="材料包目录名；补判部分产品时另起一个包")
    ap.add_argument("--first-letter", default="A", help="字母从哪个开始，补判包用不同字母以免与主包混淆")
    args = ap.parse_args()
    results = args.results.resolve()
    if args.command == "prepare":
        prepare(results, tuple(filter(None, args.exclude.split(","))), args.products.split(","), args.pack,
                args.first_letter)
    elif args.command == "disagreements":
        disagreements(results, args.pack)
    else:
        reveal(results, args.pack)


if __name__ == "__main__":
    main()
