"""Markdown versions of the site's pages, for language models and other readers that do not want HTML.

Each page's Markdown is converted from the page's own <main> element, so the two never disagree. Links to other
pages point at their Markdown versions and every URL is absolute, so a reader can follow the site in Markdown alone.
"""
from __future__ import annotations

import re

from bs4 import BeautifulSoup, NavigableString, Tag

from .html import BASE, SITE_URL

SKIP_CLASSES = {"toc", "picker", "tabs", "bar", "crumbs", "box", "progress", "lang"}


def absolute(href: str, page_links_to_md: bool = True) -> str:
    """Absolute URL of a site link, pointing page links at their Markdown version.

    @param href Link as written in the HTML.
    @param page_links_to_md Rewrite links to pages into links to their index.md.
    @returns The URL.
    """
    if not href.startswith(BASE):
        return href
    rest = href[len(BASE):]
    path, _, anchor = rest.partition("#")
    if page_links_to_md and (path == "" or path.endswith("/")):
        path += "index.md"
    return SITE_URL + path + (f"#{anchor}" if anchor else "")


def inline(node) -> str:
    """Inline Markdown of a node's content.

    @param node Element or text.
    @returns Text on one line.
    """
    if isinstance(node, NavigableString):
        return re.sub(r"\s+", " ", str(node))
    if not isinstance(node, Tag) or skipped(node):
        return ""
    if node.name == "br":
        return " "
    if node.name == "img":
        return f'![{node.get("alt", "")}]({absolute(node.get("src", ""), False)})'
    inner = "".join(inline(c) for c in node.children)
    if node.name in ("b", "strong"):
        return f"**{inner.strip()}**" if inner.strip() else ""
    if node.name == "code":
        return f"`{inner}`"
    if node.name == "a":
        text = inner.strip()
        href = node.get("href", "")
        if not text or not href:
            return text
        zoom = "zoom" in (node.get("class") or [])
        return f"[{text}]({absolute(href, not zoom)})"
    if "chip" in (node.get("class") or []):
        return f" {inner.strip()} "
    return inner


def skipped(node: Tag) -> bool:
    """Whether an element carries only presentation.

    @param node Element.
    @returns True to leave it out.
    """
    return bool(SKIP_CLASSES & set(node.get("class") or [])) or node.name in ("script", "style", "form", "button")


def cell(node: Tag) -> str:
    """A table cell as one line of Markdown.

    @param node td or th.
    @returns Text with pipes escaped.
    """
    return re.sub(r"\s+", " ", inline(node)).strip().replace("|", "\\|")


def table(node: Tag) -> str:
    """A Markdown table; rowspan and colspan cells are repeated so every row has the same width.

    @param node table.
    @returns Markdown.
    """
    grid: list[list[str]] = []
    spans: dict[tuple[int, int], str] = {}
    for r, tr in enumerate(node.find_all("tr")):
        row, c = [], 0
        for td in tr.find_all(["td", "th"], recursive=False):
            while (r, c) in spans:
                row.append(spans.pop((r, c)))
                c += 1
            text = cell(td)
            for dc in range(int(td.get("colspan", 1))):
                for dr in range(1, int(td.get("rowspan", 1))):
                    spans[(r + dr, c + dc)] = text
                row.append(text)
            c += int(td.get("colspan", 1))
        while (r, c) in spans:
            row.append(spans.pop((r, c)))
            c += 1
        grid.append(row)
    grid = [g for g in grid if any(g)]
    if not grid:
        return ""
    width = max(len(g) for g in grid)
    grid = [g + [""] * (width - len(g)) for g in grid]
    lines = ["| " + " | ".join(grid[0]) + " |", "| " + " | ".join(["---"] * width) + " |"]
    lines += ["| " + " | ".join(g) + " |" for g in grid[1:]]
    return "\n".join(lines)


def block(node, depth: int = 0) -> list[str]:
    """Markdown blocks of a node.

    @param node Element or text.
    @param depth List nesting depth.
    @returns Blocks to join with blank lines.
    """
    if isinstance(node, NavigableString):
        text = str(node).strip()
        return [text] if text else []
    if not isinstance(node, Tag) or skipped(node):
        return []
    name = node.name
    if name in ("h1", "h2", "h3", "h4"):
        return ["#" * int(name[1]) + " " + re.sub(r"\s+", " ", inline(node)).strip()]
    if name == "p":
        text = re.sub(r"[ \t]+", " ", inline(node)).strip()
        return [text] if text else []
    if name in ("ul", "ol"):
        items = []
        for i, li in enumerate(node.find_all("li", recursive=False), 1):
            marker = f"{i}." if name == "ol" else "-"
            nested = [c for c in li.children if isinstance(c, Tag) and c.name in ("ul", "ol")]
            text = re.sub(r"\s+", " ", "".join(inline(c) for c in li.children if c not in nested)).strip()
            items.append("  " * depth + f"{marker} {text}")
            for n in nested:
                items += block(n, depth + 1)
        return ["\n".join(items)]
    if name == "table":
        return [table(node)]
    if name == "dl":
        pairs = zip(node.find_all("dt"), node.find_all("dd"))
        return ["\n".join(f"- **{cell(dt)}**: {cell(dd)}" for dt, dd in pairs)]
    if name == "figure":
        caption = node.find("figcaption")
        lines = []
        for a in node.find_all("a", class_="zoom"):
            tag = a.find("span", class_="tag")
            label = cell(tag) if tag else ""
            lines.append(f'- ![{label}]({absolute(a.get("href", ""), False)})')
        text = re.sub(r"[（(]点图放大[）)]|\s*\(click to zoom\)|；?左为 Word 参考|; Word's reference on the left", "", cell(caption)) if caption else ""
        return ([f"*{text.strip('，, ')}*"] if text else []) + ["\n".join(lines)]
    if name == "div" and "chips" in (node.get("class") or []):
        parts = []
        for chip in node.find_all("span", class_="chip"):
            key = chip.find("span", class_="chip-k")
            label = cell(key) if key else ""
            if key:
                key.extract()
            parts.append(f"{label}: {cell(chip)}" if label else cell(chip))
        return [" · ".join(parts)]
    if name == "div" and node.get("data-panel"):
        tabs = node.find_previous("div", class_="tabs")
        button = tabs.find("button", attrs={"data-tab": node["data-panel"]}) if tabs else None
        return [f"## {button.get_text() if button else node['data-panel']}"] + sum((block(c, depth) for c in node.children), [])
    if name == "div" and "stats" in (node.get("class") or []):
        return ["\n".join(f'- {cell(d.find("b"))} {cell(d.find("span"))}' for d in node.find_all("div", recursive=False))]
    if name == "div" and "cards" in (node.get("class") or []):
        return ["\n".join(f'- [{cell(a.find("b"))}]({absolute(a["href"])}): {cell(a.find("span"))}' for a in node.find_all("a"))]
    if name == "nav" and "pager" in (node.get("class") or []):
        return [" · ".join(inline(a).strip() for a in node.find_all("a"))]
    return sum((block(c, depth) for c in node.children), [])


def to_markdown(html: str, title: str, canonical: str, alternates: dict[str, str], note: str) -> str:
    """The Markdown version of a page.

    @param html Full page HTML.
    @param title Page title.
    @param canonical URL of the HTML page.
    @param alternates Markdown URL by language code.
    @param note Closing note on the point in time and the source.
    @returns Markdown.
    """
    soup = BeautifulSoup(html, "html.parser")
    main = soup.find("main")
    blocks = sum((block(c) for c in main.children), []) if main else []
    first = next((i for i, b in enumerate(blocks) if b.startswith("# ")), None)
    blocks.insert(0, blocks.pop(first) if first is not None else f"# {title}")
    head = f"> HTML: {canonical} · " + " · ".join(f"{k}: {v}" for k, v in alternates.items())
    body = "\n\n".join(b for b in blocks if b.strip())
    body = re.sub(r"\n{3,}", "\n\n", body)
    return f"{blocks[0]}\n\n{head}\n\n" + body[len(blocks[0]):].lstrip() + f"\n\n---\n\n{note}\n"
