"""Render documents with locally installed products.

python3 tools/render/local.py <product> <out-dir> <file.docx>...

product: word | wps | libreoffice | onlyoffice | euro-office | wordcraft
For each input writes <out-dir>/<stem>/render.pdf, pages/pNN.png and, where the
product can save DOCX headlessly, export.docx (opened and saved without edits).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[2]
SOFFICE = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
X2T_DIR = Path("/Applications/ONLYOFFICE.app/Contents/Resources/converter")
EURO_X2T_DIR = Path(os.environ.get("EURO_OFFICE_APP", "/Applications/Euro-Office.app")) / "Contents/Resources/converter"
WORDCRAFT_CLI = Path(os.environ.get("WORDCRAFT_APP", "/Applications/WordCraft.app")) / "Contents/MacOS/wordcraft-cli"
OO_FONTS = Path.home() / "Library/Application Support/asc.onlyoffice.ONLYOFFICE/data/fonts"
# 命令行模式的 LibreOffice 只读自带的字体配置，看不到系统与用户字体；指定与普通用户相同的字体目录。
LO_ENV = {**os.environ, "FONTCONFIG_FILE": str(ROOT / "tools/render/fonts.conf")}
WPSCLI = "/Applications/wpsoffice.app/Contents/MacOS/wpscli"
WPS_STAGE = Path.home() / "Library/Containers/com.kingsoft.wpsoffice.mac/Data/tmp"
WORD_STAGE = Path.home() / "Library/Containers/com.microsoft.Word/Data/Documents"


def libreoffice(src: Path, pdf: Path, docx: Path | None) -> None:
    """Convert with headless LibreOffice.

    @param src Input document.
    @param pdf Output PDF path.
    @param docx Output DOCX path, or None to skip.
    """
    with tempfile.TemporaryDirectory() as tmp:
        targets = [("pdf", pdf)] + ([("docx:MS Word 2007 XML", docx)] if docx else [])
        for fmt, dst in targets:
            subprocess.run([SOFFICE, "--headless", "--convert-to", fmt, "--outdir", tmp, str(src)],
                           check=True, capture_output=True, timeout=300, env=LO_ENV)
            shutil.move(Path(tmp) / f"{src.stem}.{fmt.split(':')[0]}", dst)


def onlyoffice(src: Path, pdf: Path, docx: Path | None, converter: Path = X2T_DIR) -> None:
    """Convert with the ONLYOFFICE Desktop Editors converter (x2t).

    The desktop app must have been started once so that its font cache exists.

    @param src Input document.
    @param pdf Output PDF path.
    @param docx Output DOCX path, or None to skip.
    @param converter Directory holding x2t.
    """
    for fmt, dst in [(513, pdf)] + ([(65, docx)] if docx else []):
        x2t(src, dst, fmt, converter)


def x2t(src: Path, dst: Path, fmt: int, converter: Path) -> None:
    """Run one x2t conversion.

    @param src Input file.
    @param dst Output file.
    @param fmt x2t output format code (513 PDF, 65 DOCX, 8193 editor binary).
    @param converter Directory holding x2t.
    """
    with tempfile.TemporaryDirectory() as tmp:
        params = Path(tmp) / "params.xml"
        params.write_text(
            '<?xml version="1.0" encoding="utf-8"?><TaskQueueDataConvert>'
            f"<m_sFileFrom>{src}</m_sFileFrom><m_sFileTo>{dst}</m_sFileTo><m_nFormatTo>{fmt}</m_nFormatTo>"
            f"<m_sAllFontsPath>{OO_FONTS / 'AllFonts.js'}</m_sAllFontsPath><m_sFontDir>{OO_FONTS}</m_sFontDir>"
            f"<m_sTempDir>{tmp}</m_sTempDir></TaskQueueDataConvert>", encoding="utf-8")
        subprocess.run(["./x2t", str(params)], cwd=converter, check=True, capture_output=True, timeout=300)
    if not dst.exists():
        raise RuntimeError(f"x2t 未生成 {dst.name}")


def euro_office(src: Path, pdf: Path, docx: Path | None) -> None:
    """Convert with the Euro-Office converter, an x2t build; it reads the same font cache as ONLYOFFICE.

    @param src Input document.
    @param pdf Output PDF path.
    @param docx Output DOCX path, or None to skip.
    """
    # Its x2t cannot write to a path with non-ASCII characters, so it writes into an ASCII temp folder first.
    # DOCX to DOCX only repacks the input; the editor's own save goes through its internal format, so the export
    # does the same: DOCX to the editor binary, then the binary to DOCX.
    with tempfile.TemporaryDirectory() as tmp:
        tmp_pdf = Path(tmp) / "render.pdf"
        onlyoffice(src, tmp_pdf, None, EURO_X2T_DIR)
        shutil.move(tmp_pdf, pdf)
        if docx:
            binary, tmp_docx = Path(tmp) / "editor.bin", Path(tmp) / "export.docx"
            x2t(src, binary, 8193, EURO_X2T_DIR)
            x2t(binary, tmp_docx, 65, EURO_X2T_DIR)
            shutil.move(tmp_docx, docx)


def wordcraft(src: Path, pdf: Path, docx: Path | None) -> None:
    """Convert with the WordCraft command line.

    @param src Input document.
    @param pdf Output PDF path.
    @param docx Output DOCX path, or None to skip.
    """
    for dst in [pdf] + ([docx] if docx else []):
        subprocess.run([str(WORDCRAFT_CLI), "convert", str(src), str(dst)], check=True, capture_output=True, timeout=300)


def wps(src: Path, pdf: Path, docx: Path | None) -> None:
    """Print to PDF with WPS for Mac; WPS has no headless DOCX save.

    @param src Input document.
    @param pdf Output PDF path.
    @param docx Ignored.
    """
    WPS_STAGE.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=WPS_STAGE) as tmp:
        staged = Path(tmp) / "in.docx"
        shutil.copyfile(src, staged)
        subprocess.run([WPSCLI, "word2pdf", str(staged), "--output", tmp + "/", "--timeout", "120"],
                       capture_output=True, timeout=180)
        shutil.move(Path(tmp) / "in.pdf", pdf)


def word(src: Path, pdf: Path, docx: Path | None) -> None:
    """Open and save with Microsoft Word through AppleScript.

    @param src Input document.
    @param pdf Output PDF path.
    @param docx Output DOCX path, or None to skip.
    """
    script = ROOT / "tools/word/word.applescript"
    with tempfile.TemporaryDirectory(dir=WORD_STAGE) as tmp:
        staged = Path(tmp) / "in.docx"
        shutil.copyfile(src, staged)
        for fmt, dst in [("pdf", pdf)] + ([("docx", docx)] if docx else []):
            out = Path(tmp) / f"out.{fmt}"
            subprocess.run(["osascript", str(script), str(staged), str(out), fmt], check=True,
                           capture_output=True, timeout=300)
            shutil.move(out, dst)


PRODUCTS = {"libreoffice": libreoffice, "onlyoffice": onlyoffice, "euro-office": euro_office, "wordcraft": wordcraft, "wps": wps, "word": word}


def pages(pdf: Path, out: Path) -> int:
    """Rasterize every page at 1.5x.

    @param pdf Rendered PDF.
    @param out Directory for pNN.png.
    @returns Page count.
    """
    out.mkdir(parents=True, exist_ok=True)
    doc = pdfium.PdfDocument(pdf)
    for i, page in enumerate(doc):
        page.render(scale=1.5).to_pil().convert("RGB").save(out / f"p{i + 1:02d}.png")
    return len(doc)


def main() -> None:
    """Render each input and write a status.json per document."""
    product, out_dir, *files = sys.argv[1:]
    convert = PRODUCTS[product]
    for f in map(Path, files):
        dest = Path(out_dir) / f.stem
        dest.mkdir(parents=True, exist_ok=True)
        status = {"file": f.name, "product": product}
        try:
            convert(f.resolve(), dest / "render.pdf", None if product == "wps" else dest / "export.docx")
            status.update(status="ok", pages=pages(dest / "render.pdf", dest / "pages"))
        except Exception as exc:  # noqa: BLE001 - every failure is a recorded result
            status.update(status="failed", error=str(exc)[:300])
        (dest / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n")
        print(json.dumps(status, ensure_ascii=False))


if __name__ == "__main__":
    main()
