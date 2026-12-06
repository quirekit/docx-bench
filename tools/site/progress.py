"""The Classic progress page: every shortcoming the benchmark found in QuireKit Classic, ticked off as it is fixed.

Items live in progress/classic-<round>.yaml. An item is ticked when its fix has landed on QuireKit main and is marked
re-tested once a later round confirms it.
"""
from __future__ import annotations

import yaml

from .data import ROOT, Round
from .html import e, page, url
from .i18n import L, en, tr

GROUPS = [("display-main", "显示：常用与一般功能", "Display: common and ordinary features"),
          ("display-rare", "显示：冷门功能", "Display: rare features"),
          ("edit", "编辑：常用功能还不能在界面里改", "Editing: common features not yet editable in the UI"),
          ("export", "导出：界面里改了，导出没带全", "Export: changed in the UI but not fully exported")]
STATUS = {"todo": ("待修", "To do"), "fixed": ("已修复，待下一轮复测", "Fixed, to be re-tested next round"),
          "verified": ("复测通过", "Re-tested and passed")}


def load_items(rnd: Round) -> dict:
    """Read the progress file of a round.

    @param rnd Round.
    @returns The parsed file, or an empty one when the round has none.
    """
    path = ROOT / "progress" / f"classic-{rnd.date[:7]}.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8")) if path.exists() else {"items": []}


def group_of(rnd: Round, item: dict) -> str:
    """Which section of the page an item belongs to.

    @param rnd Round.
    @param item Progress item.
    @returns Group key.
    """
    if item["dim"] != "display":
        return item["dim"]
    return "display-rare" if rnd.probe(item["probe"]).weight == 1 else "display-main"


def row(rnd: Round, item: dict) -> str:
    """One checklist line.

    @param rnd Round.
    @param item Progress item.
    @returns HTML.
    """
    probe = rnd.probe(item["probe"])
    done = item["status"] != "todo"
    zh, en_text = STATUS[item["status"]]
    when = f' · {item["date"]}' if item.get("date") else ""
    return (f'<li class="task {item["status"]}"><span class="box" aria-hidden="true">{"✓" if done else ""}</span>'
            f'<span class="what">{e(L(item["zh"], item["en"]))}</span>'
            f'<a class="muted small" href="{url(f"probes/{probe.id}/")}#classic">{e(probe.id)} {e(tr(probe.name))}</a>'
            f'<span class="tier t{probe.weight}">{e(tr(probe.tier))}</span>'
            f'<span class="state">{e(L(zh, en_text))}{e(str(when))}</span></li>')


def progress_page(rnd: Round) -> str:
    """The progress page.

    @param rnd Round.
    @returns Document.
    """
    data = load_items(rnd)
    items = data["items"]
    done = sum(i["status"] != "todo" for i in items)
    sections = []
    for key, zh, en_text in GROUPS:
        part = [i for i in items if group_of(rnd, i) == key]
        if not part:
            continue
        part.sort(key=lambda i: (i["status"] == "todo", -rnd.probe(i["probe"]).weight, i["probe"]))
        n = sum(i["status"] != "todo" for i in part)
        sections.append(f'<h2>{e(L(zh, en_text))} <span class="muted small">{n} / {len(part)}</span></h2>'
                        f'<ul class="tasks">{"".join(row(rnd, i) for i in part)}</ul>')
    pct = 100 * done / len(items) if items else 0
    if en():
        intro = f"""<h1>QuireKit Classic: fixing what the benchmark found</h1>
<p class="lead">This round found {len(items)} shortcomings in QuireKit Classic. We are closing them, common and ordinary features first, and tick each one here as its fix lands.</p>
<div class="progress"><span style="--w:{pct:.0f}%"></span></div>
<p><b>{done} / {len(items)}</b> fixed on QuireKit main · updated {e(str(data.get("updated", "")))} · tested version {e(str(data.get("tested", "")))}</p>
<p class="note">A tick means the fix has landed in QuireKit's code, not that the benchmark has confirmed it. The scores on this site stay those of the tested version; fixed items are re-tested in the next round and only then counted. Rare features are scheduled as needed.</p>"""
    else:
        intro = f"""<h1>QuireKit Classic 短板补齐进度</h1>
<p class="lead">本轮测评在 QuireKit Classic 上发现了 {len(items)} 处短板。我们正在逐项补齐，常用与一般功能优先，每修好一项就在这里打钩。</p>
<div class="progress"><span style="--w:{pct:.0f}%"></span></div>
<p><b>{done} / {len(items)}</b> 已在 QuireKit main 修复 · 更新于 {e(str(data.get("updated", "")))} · 测试版本 {e(str(data.get("tested", "")))}</p>
<p class="note">打钩表示修复已进入 QuireKit 代码，不代表测评已经确认。本站的分数仍是测试版本的分数；已修复的项在下一轮测评中复测，通过后才计入。冷门功能按需排期。</p>"""
    body = intro + "".join(sections)
    return page("classic-progress/", L("QuireKit Classic 短板补齐进度", "QuireKit Classic: fixing what the benchmark found"),
                L(f"DOCX 兼容性测评在 QuireKit Classic 上发现的 {len(items)} 处短板与修复进度，已修复 {done} 项，逐项打钩。",
                  f"The {len(items)} shortcomings the DOCX compatibility benchmark found in QuireKit Classic and their progress: {done} fixed so far, ticked one by one."),
                body, [("products/", L("产品", "Products")), ("classic-progress/", L("Classic 补齐进度", "Classic progress"))])
