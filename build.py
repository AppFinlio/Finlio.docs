#!/usr/bin/env python3
"""
Builds the Finlio Docs site: every Markdown page in content/ becomes an HTML page beside this file,
with the sidebar, the "On this page" list, previous and next links, and the search index.

    pip install -r requirements.txt
    python3 build.py

Edit content/, never the HTML: the next build writes over it.
"""

import html
import json
import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).resolve().parent
CONTENT = ROOT / "content"
REPO = "https://github.com/AppFinlio/Finlio.docs"

# The sidebar, in reading order. Each entry is a page in content/ (without .md) and its label.
NAV = [
    ("Get started", [("index", "Introduction"), ("changelog", "What's changed")]),
    ("Guides", [
        ("guides/how-we-work", "How we work"),
        ("guides/writing-style", "Writing at Finlio"),
        ("guides/security", "Security"),
        ("guides/sign-in-and-codes", "Sign-in codes"),
    ]),
    ("Proposals", [
        ("proposals/index", "Roadmap"),
        ("proposals/00-foundations", "Foundations"),
        ("proposals/01-hosting-and-costs", "Hosting and costs"),
        ("proposals/02-accounts-and-backend", "Accounts and backend"),
        ("proposals/03-finlio-chat-with-gemini", "Finlio Chat with Gemini"),
        ("proposals/04-mcp", "MCP"),
        ("proposals/05-real-transactions", "Real transactions"),
        ("proposals/06-subscriptions", "Subscriptions"),
        ("proposals/07-store-launch", "Store launch"),
        ("proposals/08-later", "Later"),
    ]),
]

CALLOUTS = {"NOTE": "Note", "TIP": "Tip", "IMPORTANT": "Important", "WARNING": "Warning", "CAUTION": "Caution"}

ICONS = {
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    "github": '<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.9a3.4 3.4 0 0 0-.9-2.6c3.1-.3 6.4-1.5 6.4-7a5.4 5.4 0 0 0-1.5-3.8 5 5 0 0 0-.1-3.8s-1.2-.3-3.9 1.5a13.4 13.4 0 0 0-7 0C6.3 1.6 5.1 2 5.1 2a5 5 0 0 0-.1 3.8A5.4 5.4 0 0 0 3.5 9.6c0 5.4 3.3 6.6 6.4 7a3.4 3.4 0 0 0-.9 2.6V22"/>',
    "left": '<path d="m15 18-6-6 6-6"/>',
    "right": '<path d="m9 18 6-6-6-6"/>',
    "edit": '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
}


def icon(name: str, size: int = 18) -> str:
    return (f'<svg class="icon" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def read_page(slug: str):
    """The page's title, its one-line description, and its body as Markdown."""
    text = (CONTENT / f"{slug}.md").read_text(encoding="utf-8")
    title, lead = slug, ""
    title_match = re.match(r"\s*# (.+)\n", text)
    if title_match:
        title, text = title_match.group(1).strip(), text[title_match.end():]
    # A first paragraph that is all bold is the page's one-line description.
    lead_match = re.match(r"\s*\*\*([^\n]+)\*\*[ \t]*\n", text)
    if lead_match:
        lead, text = lead_match.group(1), text[lead_match.end():]
    text = "\n".join(line for line in text.splitlines() if line.strip() != "<br>")
    return title, lead, text


def to_html(body: str) -> str:
    # Diagrams: kept as their Mermaid source, drawn in the browser.
    diagrams = []

    def keep_diagram(match):
        diagrams.append(match.group(1))
        return f"\n\nDIAGRAM{len(diagrams) - 1}END\n\n"

    body = re.sub(r"```mermaid\n(.*?)```", keep_diagram, body, flags=re.S)

    # GitHub's callouts, "> [!NOTE]", become callout boxes.
    def callout(match):
        kind = match.group(1)
        inner = re.sub(r"^> ?", "", match.group(2), flags=re.M)
        return (f'\n<div class="callout callout-{kind.lower()}" markdown="1">\n'
                f'<p class="callout-title">{CALLOUTS[kind]}</p>\n\n{inner}\n\n</div>\n')

    body = re.sub(r"^> \[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\n((?:>.*\n?)+)", callout, body, flags=re.M)

    md = markdown.Markdown(extensions=["tables", "fenced_code", "md_in_html", "toc", "sane_lists"],
                           extension_configs={"toc": {"permalink": False}})
    out = md.convert(body)

    for i, source in enumerate(diagrams):
        out = out.replace(f"<p>DIAGRAM{i}END</p>", f'<div class="diagram"><pre class="mermaid">{html.escape(source)}</pre></div>')

    # Links between pages: .md becomes .html. Links to other sites stay as they are.
    out = re.sub(r'href="(?!https?:|mailto:|#)([^"#]+)\.md(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', out)
    out = re.sub(r'href="(https?://[^"]+)"', r'href="\1" target="_blank" rel="noopener"', out)
    out = out.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
    return out


def headings(body_html: str):
    return [(m.group(1), re.sub(r"<[^>]+>", "", m.group(2))) for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', body_html)]


def page_html(slug, group, title, lead, body_html, prev_page, next_page, order):
    depth = "../" * slug.count("/")
    href = lambda s: f"{depth}{s}.html"

    sidebar = []
    for group_name, pages in NAV:
        links = "".join(
            f'<a href="{href(s)}"{" aria-current=\"page\"" if s == slug else ""}>{html.escape(label)}</a>'
            for s, label in pages if s in order)
        sidebar.append(f'<div class="nav-group"><p>{group_name}</p>{links}</div>')

    toc = headings(body_html)
    toc_html = "".join(f'<a href="#{i}">{html.escape(t)}</a>' for i, t in toc)

    def pager_card(page, which):
        if not page:
            return "<span></span>"
        s, label = page
        arrow = icon("left" if which == "Previous" else "right", 16)
        return (f'<a class="pager-{which.lower()}" href="{href(s)}"><small>{which}</small>'
                f'<strong>{arrow if which == "Previous" else ""}{html.escape(label)}{arrow if which == "Next" else ""}</strong></a>')

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0a0a0b" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#f3f3f5" media="(prefers-color-scheme: light)">
<title>{html.escape(title)} · Finlio Docs</title>
<meta name="description" content="{html.escape(lead)}">
<link rel="icon" href="{depth}assets/finlio-logo.png">
<link rel="stylesheet" href="{depth}assets/style.css">
<script>try{{var t=localStorage.getItem("finlio-docs-theme");document.documentElement.dataset.theme=t==="light"?"light":"dark"}}catch(e){{document.documentElement.dataset.theme="dark"}}</script>
</head>
<body>
<a class="skip" href="#content">Skip to the page</a>
<header class="topbar">
  <button class="icon-button menu-button" type="button" aria-label="Open the menu" aria-controls="sidebar" aria-expanded="false">{icon("menu")}</button>
  <a class="brand" href="{href("index")}"><img src="{depth}assets/finlio-logo.png" alt="" width="28" height="28"><span>Finlio</span><em>Docs</em></a>
  <button class="search-button" type="button" aria-label="Search the docs">{icon("search", 16)}<span>Search</span><kbd>/</kbd></button>
  <nav class="top-links" aria-label="Elsewhere">
    <a class="icon-button" href="{REPO}" target="_blank" rel="noopener" aria-label="Finlio.docs on GitHub">{icon("github")}</a>
    <button class="icon-button theme-button" type="button" aria-label="Switch between light and dark">{icon("sun")}{icon("moon")}</button>
  </nav>
</header>
<div class="layout">
  <nav class="sidebar" id="sidebar" aria-label="Docs">{"".join(sidebar)}</nav>
  <main class="content" id="content">
    <p class="eyebrow">{html.escape(group)}</p>
    <h1>{html.escape(title)}</h1>
    {f'<p class="lead">{html.escape(lead)}</p>' if lead else ""}
    <article class="prose">{body_html}</article>
    <nav class="pager" aria-label="Previous and next">{pager_card(prev_page, "Previous")}{pager_card(next_page, "Next")}</nav>
    <footer class="page-footer">
      <a href="{REPO}/blob/main/content/{slug}.md" target="_blank" rel="noopener">{icon("edit", 15)}Edit this page on GitHub</a>
      <span>© 2026 Gokulakrishnxn. All rights reserved.</span>
    </footer>
  </main>
  <aside class="toc" aria-label="On this page">{f'<p>On this page</p>{toc_html}' if toc else ""}</aside>
</div>
<div class="search" hidden>
  <div class="search-panel" role="dialog" aria-modal="true" aria-label="Search the docs">
    <label class="search-field">{icon("search", 16)}<input type="search" placeholder="Search the docs" autocomplete="off" aria-label="Search the docs"><kbd>Esc</kbd></label>
    <div class="search-results" role="listbox"></div>
  </div>
</div>
<script>window.FINLIO_ROOT = "{depth}";</script>
<script src="{depth}assets/search-index.js"></script>
<script src="{depth}assets/docs.js"></script>
</body>
</html>
"""


def main():
    order = [s for _, pages in NAV for s, _ in pages if (CONTENT / f"{s}.md").exists()]
    labels = {s: label for _, pages in NAV for s, label in pages}
    groups = {s: g for g, pages in NAV for s, _ in pages}
    index = []
    for i, slug in enumerate(order):
        title, lead, body = read_page(slug)
        body_html = to_html(body)
        prev_page = (order[i - 1], labels[order[i - 1]]) if i > 0 else None
        next_page = (order[i + 1], labels[order[i + 1]]) if i + 1 < len(order) else None
        out = ROOT / f"{slug}.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page_html(slug, groups[slug], title, lead, body_html, prev_page, next_page, order), encoding="utf-8")
        index.append({"url": f"{slug}.html", "title": title, "group": groups[slug], "lead": lead,
                      "headings": [{"id": h, "text": t} for h, t in headings(body_html)]})
        print(f"built {slug}.html")
    (ROOT / "assets" / "search-index.js").write_text(
        "window.FINLIO_SEARCH = " + json.dumps(index, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print(f"built assets/search-index.js ({len(index)} pages)")


if __name__ == "__main__":
    main()
