"""Capture Euro-Office desktop editor pages as display screenshots.

python3 tools/ui/euro_office.py <out-dir> <file.docx>...

Euro-Office is a CEF app; it is started with Chromium's remote debugging port, and each input is opened as a copy
in its own editor tab. Over the DevTools protocol the tab's viewport is set to 1500x1700 CSS pixels at device scale 2
(a taller window than the screen allows, so that a whole page fits below the toolbar), the document is zoomed to
113% (the editor's 100% is 96 dpi, so this is 3 pixels per point) and spelling is switched off. For every page the
editor goes to the page, and the page rect the editor reports is captured with Page.captureScreenshot into
<out-dir>/<stem>/ui/pNN.png.
"""
from __future__ import annotations

import base64
import itertools
import json
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

import websocket

APP = "/Applications/Euro-Office.app"
PORT = 9333
ZOOM = 113
VIEWPORT = (1500, 1700)
EDITOR = 'document.querySelector("iframe").contentWindow'


def targets() -> list[dict]:
    return json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json", timeout=10))


class Tab:
    """DevTools connection to one editor tab."""

    def __init__(self, target: dict):
        self.target = target
        self.ws = websocket.create_connection(target["webSocketDebuggerUrl"], timeout=120, suppress_origin=True)
        self.ids = itertools.count(1)

    def call(self, method: str, **params) -> dict:
        i = next(self.ids)
        self.ws.send(json.dumps({"id": i, "method": method, "params": params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == i:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg["result"]

    def js(self, expr: str):
        r = self.call("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        if "exceptionDetails" in r:
            raise RuntimeError(r["exceptionDetails"].get("exception", {}).get("description", "JS 出错")[:300])
        return r["result"].get("value")

    def shot(self, clip: dict) -> bytes:
        return base64.b64decode(self.call("Page.captureScreenshot", format="png", clip={**clip, "scale": 1})["data"])


def open_tab(path: Path) -> Tab:
    """Open a document in Euro-Office and wait until the editor has laid out its pages.

    @returns The editor tab.
    """
    subprocess.run(["open", "-a", APP, str(path)], check=True)
    for _ in range(120):
        time.sleep(1)
        found = [t for t in targets() if t["type"] == "page" and f"title={path.name}" in t["url"]]
        if found:
            tab = Tab(found[0])
            break
    else:
        raise RuntimeError("Euro-Office 没有打开文档")
    last, same = None, 0
    for _ in range(120):
        time.sleep(1)
        try:
            n = tab.js(f"{EDITOR}.editor && {EDITOR}.editor.getCountPages && {EDITOR}.editor.getCountPages()")
        except RuntimeError:
            n = None
        same = same + 1 if n and n == last else 0
        last = n
        if same >= 3:
            return tab
    raise RuntimeError("文档没有排版完成")


def page_rect(tab: Tab, i: int) -> dict | None:
    """Scroll page i (0-based) to just below the top of the view.

    @returns Its viewport clip, or None when it is not yet wholly inside the view.
    """
    r = tab.js(f"""(() => {{
        const w = {EDITOR}, p = w.editor.WordControl.m_oDrawingDocument.m_arrPages[{i}].drawingPage;
        const v = w.document.getElementById("id_main_view").getBoundingClientRect();
        return [v.x, v.y, v.height, p.left, p.top, p.right, p.bottom];
    }})()""")
    vx, vy, vh, left, top, right, bottom = r
    if top < 0 or bottom > vh:
        tab.js(f"{EDITOR}.editor.WordControl.m_oScrollVerApi.scrollByY({top - 20})")
        return None
    return {"x": vx + left, "y": vy + top, "width": right - left, "height": bottom - top}


def shoot(src: Path, dest: Path, tmp: Path) -> dict:
    """Capture every page of one document.

    @returns Status record.
    """
    staged = tmp / f"benchui-{src.stem.split('-')[0]}-{time.time_ns() % 10**6}.docx"
    shutil.copyfile(src, staged)
    tab = open_tab(staged)
    try:
        tab.call("Emulation.setDeviceMetricsOverride", width=VIEWPORT[0], height=VIEWPORT[1], deviceScaleFactor=2,
                 mobile=False)
        time.sleep(1)
        tab.js(f"{EDITOR}.editor.asc_setSpellCheck(false)")
        tab.js(f"{EDITOR}.editor.zoom({ZOOM})")
        time.sleep(2)
        pages = tab.js(f"{EDITOR}.editor.getCountPages()")
        out = dest / "ui"
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        boxes = []
        for i in range(pages):
            tab.js(f"{EDITOR}.editor.goToPage({i})")
            clip = None
            for _ in range(20):
                time.sleep(0.5)
                clip = page_rect(tab, i)
                if clip:
                    break
            if not clip:
                raise RuntimeError(f"p{i + 1:02d}: 页面没有完整进入视图")
            tab.js(f"{EDITOR}.editor.WordControl.m_oDrawingDocument.TargetEnd()")  # the caret Go To left on the page
            # Pictures and charts are painted late: capture until two agree.
            last = None
            for _ in range(10):
                time.sleep(1)
                png = tab.shot(clip)
                if png == last:
                    break
                last = png
            (out / f"p{i + 1:02d}.png").write_bytes(png)
            boxes.append([round(v, 2) for v in clip.values()])
        return {"file": src.name, "product": "euro-office", "status": "ok", "pages": pages, "zoom": ZOOM,
                "px_per_pt": round(ZOOM / 100 * 96 / 72 * 2, 2),
                "boxes": boxes}
    finally:
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json/close/{tab.target['id']}", timeout=10)
        except OSError:
            pass
        time.sleep(2)


def main() -> None:
    """Capture each input and write <stem>/ui/status.json."""
    out_dir, *files = sys.argv[1:]
    started = None
    try:
        targets()
    except OSError:
        started = subprocess.Popen([f"{APP}/Contents/MacOS/Euro-Office", f"--remote-debugging-port={PORT}"],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(8)
    with tempfile.TemporaryDirectory() as t:
        for f in map(Path, files):
            dest = Path(out_dir) / f.stem
            try:
                status = shoot(f.resolve(), dest, Path(t))
            except Exception as exc:  # noqa: BLE001 - every failure is a recorded result
                status = {"file": f.name, "product": "euro-office", "status": "failed", "error": str(exc)[:300]}
            (dest / "ui").mkdir(parents=True, exist_ok=True)
            (dest / "ui/status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n")
            print(json.dumps({k: v for k, v in status.items() if k != "boxes"}, ensure_ascii=False), flush=True)
    if started:
        started.terminate()


if __name__ == "__main__":
    main()
