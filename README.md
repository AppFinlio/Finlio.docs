<div align="center">

<img src="assets/finlio-logo.png" alt="" width="88">

# Finlio Docs

**How Finlio works, and what it builds next.**

[finliodocs.netlify.app](https://finliodocs.netlify.app/)

</div>

<br>

## What it is

The guides and proposals behind Finlio, as a docs site: a sidebar, search, "On this page", light and dark themes, and diagrams. Plain HTML, CSS and JavaScript, with no framework.

| Section | Pages |
|---|---|
| Get started | [Introduction](content/index.md) · [What's changed](content/changelog.md) |
| Guides | [How we work](content/guides/how-we-work.md) · [Writing at Finlio](content/guides/writing-style.md) · [Security](content/guides/security.md) |
| Proposals | [Roadmap](content/proposals/index.md) and nine proposals, from [foundations](content/proposals/00-foundations.md) to [what comes later](content/proposals/08-later.md) |

<br>

## Read it

Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
```

Then open [localhost:8000](http://localhost:8000).

The live site is **[finliodocs.netlify.app](https://finliodocs.netlify.app/)**, deployed by Netlify from `main`.

<br>

## Change it

Write in `content/`, never in the HTML. The build turns each Markdown page into its HTML page.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build.py
```

| To | Do |
|---|---|
| Edit a page | Change its file in `content/`, then build |
| Add a page | Add it to `content/`, then to `NAV` in `build.py`, then build |
| Add a callout | `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]` or `> [!WARNING]`, as on GitHub |
| Add a diagram | A ` ```mermaid ` block. It's drawn in the reader's theme |

Every doc follows [Writing at Finlio](content/guides/writing-style.md). On every push, GitHub checks that the HTML was built from the latest content.

<br>

## How it's built

```text
content/         The pages, in Markdown. This is what you edit
build.py         Turns content/ into the HTML pages and the search index
assets/          Styles, the script for search, theme and menu, and the logo
*.html           The site itself, written by build.py
```

<br>

## Licence

**Copyright © 2026 Gokulakrishnxn. All rights reserved.** See [LICENSE](LICENSE).
