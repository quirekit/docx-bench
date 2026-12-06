"""Reopen products' exported DOCX in Microsoft Word and print them to PDF.

python3 tools/word/reopen.py <results-dir>/<product> [export.docx export-edited.docx]

For each <doc>/<export> writes <doc>/word-reopen/<export-stem>.pdf and pages, and records
the outcome in <doc>/word-reopen/status.json. A file Word cannot open within the timeout is
recorded as "blocked" and the run stops, because Word is then usually showing a repair
prompt that must be read and dismissed by hand before anything else can open.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[2]
STAGE = Path.home() / "Library/Containers/com.microsoft.Word/Data/Documents"


def reopen(src: Path, pdf: Path) -> str:
    """Open one DOCX in Word and save it as PDF.

    @param src Exported DOCX.
    @param pdf Output PDF path.
    @returns ok, or blocked when Word did not open the document.
    """
    with tempfile.TemporaryDirectory(dir=STAGE) as tmp:
        # A unique name, so a window Word left behind for an earlier file never matches this one.
        staged = Path(tmp) / f"bench-{time.time_ns()}.docx"
        shutil.copyfile(src, staged)
        out = Path(tmp) / "out.pdf"
        run = subprocess.run(["osascript", str(ROOT / "tools/word/word.applescript"), str(staged), str(out), "pdf"],
                             capture_output=True, text=True, timeout=420)
        if run.returncode != 0 or not out.exists():
            return "blocked: " + run.stderr.strip()[:200]
        shutil.move(out, pdf)
    return "ok"


def main() -> None:
    """Reopen every export under one product's results."""
    product_dir, *names = sys.argv[1:]
    names = names or ["export.docx", "export-edited.docx"]
    for doc in sorted(p for p in Path(product_dir).iterdir() if p.is_dir()):
        dest = doc / "word-reopen"
        status_file = dest / "status.json"
        status = json.loads(status_file.read_text()) if status_file.exists() else {}
        for name in names:
            src = doc / name
            if not src.exists() or status.get(name, {}).get("result", "").startswith(("ok", "corrupt")):
                continue
            dest.mkdir(exist_ok=True)
            pdf = dest / f"{src.stem}.pdf"
            result = reopen(src, pdf)
            entry = {"result": result}
            if result == "ok":
                pages = dest / src.stem
                pages.mkdir(exist_ok=True)
                document = pdfium.PdfDocument(pdf)
                for i, page in enumerate(document):
                    page.render(scale=1.5).to_pil().convert("RGB").save(pages / f"p{i + 1:02d}.png")
                entry["pages"] = len(document)
            status[name] = entry
            status_file.write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n")
            print(doc.name, name, json.dumps(entry, ensure_ascii=False), flush=True)
            if result != "ok":
                sys.exit(2)


if __name__ == "__main__":
    main()
