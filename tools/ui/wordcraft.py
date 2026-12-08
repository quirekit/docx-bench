"""Capture WordCraft editor pages for display judging.

python3 tools/ui/wordcraft.py <out-dir> <file.docx>...

WordCraft is started with its localhost control channel and a one-off token. Each input is opened as a copy in
Print Layout with spelling as you type switched off (put back afterwards), and every page is drawn with ui.render,
the page renderer of the editor canvas, at scale 3 (3 pixels per point), into <out-dir>/<stem>/ui/pNN.png. It shows
review markup as the editor does and does not go through PDF export. Window screenshots are not used: the window
handles injected scrolling only while macOS keeps presenting its frames, which an unattended run cannot rely on.
"""
from __future__ import annotations

import json
import secrets
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

APP = "/Applications/WordCraft.app/Contents/MacOS/WordCraft"
PORT = 7983
SCALE = 3


class Control:
    """One authenticated connection to WordCraft's control channel."""

    def __init__(self, token: str):
        for _ in range(120):
            try:
                self.sock = socket.create_connection(("127.0.0.1", PORT), timeout=120)
                break
            except OSError:
                time.sleep(0.5)
        else:
            raise RuntimeError("WordCraft 控制端口未开启")
        self.file = self.sock.makefile("rwb")
        self.n = 0
        self.call("auth", token=token)

    def call(self, method: str, **params):
        """Send one request and return its result; an error reply raises."""
        self.n += 1
        self.file.write(json.dumps({"id": self.n, "method": method, "params": params}).encode() + b"\n")
        self.file.flush()
        reply = json.loads(self.file.readline())
        if not reply.get("ok"):
            raise RuntimeError(f"{method}: {reply.get('error')}")
        return reply.get("result")

    def run(self, command: str, **params):
        """Execute an engine or UI command."""
        return self.call("engine.execute", command=command, params=params)


def spelling(ctl: Control) -> bool:
    return bool(ctl.call("ui.inspect")["ui"]["checkSpelling"])


def shoot(ctl: Control, src: Path, dest: Path, tmp: Path, state: dict) -> dict:
    """Render every page of one document.

    @param state Spelling as you type before the run, recorded with the first open document.
    @returns Status record.
    """
    staged = tmp / f"benchui-{src.stem.split('-')[0]}-{time.time_ns() % 10**6}.docx"
    shutil.copyfile(src, staged)
    ctl.run("file.open", path=str(staged))
    try:
        state.setdefault("spelling", spelling(ctl))
        if spelling(ctl):
            ctl.run("review.proofing")
        ctl.run("view.printLayout")
        time.sleep(2)
        pages = ctl.run("review.wordCount")["pages"]
        out = dest / "ui"
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        for n in range(1, pages + 1):
            ctl.call("ui.render", path=str(out / f"p{n:02d}.png"), page=n, scale=SCALE)
        return {"file": src.name, "product": "wordcraft", "status": "ok", "pages": pages, "method": "ui.render",
                "px_per_pt": SCALE}
    finally:
        if state.get("last") and spelling(ctl) != state["spelling"]:
            ctl.run("review.proofing")
        ctl.run("file.close", force=True)
        time.sleep(1)


def main() -> None:
    """Render each input and write <stem>/ui/status.json."""
    out_dir, *files = sys.argv[1:]
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        token_file = tmp / "token"
        token_file.write_text(secrets.token_hex(32))  # WordCraft wants 64 hex digits in a file only its owner reads
        token_file.chmod(0o600)
        app = subprocess.Popen([APP, "--control", str(PORT), "--control-token-file", str(token_file)],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            ctl = Control(token_file.read_text())
            state: dict = {}
            for i, f in enumerate(map(Path, files)):
                state["last"] = i == len(files) - 1
                dest = Path(out_dir) / f.stem
                try:
                    status = shoot(ctl, f.resolve(), dest, tmp, state)
                except Exception as exc:  # noqa: BLE001 - every failure is a recorded result
                    status = {"file": f.name, "product": "wordcraft", "status": "failed", "error": str(exc)[:300]}
                (dest / "ui").mkdir(parents=True, exist_ok=True)
                (dest / "ui/status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n")
                print(json.dumps(status, ensure_ascii=False), flush=True)
            for entry in ctl.call("ui.inspect")["ui"].get("recent", []) or []:
                if "/benchui-" in entry:
                    ctl.run("ui.recentRemove", path=entry)
            ctl.call("ui.quit", force=True)
            app.wait(60)
        finally:
            if app.poll() is None:
                app.terminate()


if __name__ == "__main__":
    main()
