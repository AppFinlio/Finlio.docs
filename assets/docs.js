// Finlio Docs: theme, menu, search, "On this page", copy buttons and diagrams. No build step, no framework.
(() => {
  const root = document.documentElement;
  const base = window.FINLIO_ROOT || "";

  /* ── Theme ─────────────────────────────── */
  const themeButton = document.querySelector(".theme-button");
  themeButton?.addEventListener("click", () => {
    const next = root.dataset.theme === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    try { localStorage.setItem("finlio-docs-theme", next); } catch {}
    drawDiagrams();
  });

  /* ── Menu on small screens ─────────────────────────────── */
  const menuButton = document.querySelector(".menu-button");
  const setMenu = (open) => {
    document.body.classList.toggle("nav-open", open);
    menuButton?.setAttribute("aria-expanded", String(open));
    menuButton?.setAttribute("aria-label", open ? "Close the menu" : "Open the menu");
  };
  menuButton?.addEventListener("click", () => setMenu(!document.body.classList.contains("nav-open")));
  document.querySelector(".sidebar")?.addEventListener("click", (event) => { if (event.target.closest("a")) setMenu(false); });
  document.addEventListener("click", (event) => {
    if (document.body.classList.contains("nav-open") && !event.target.closest(".sidebar, .menu-button")) setMenu(false);
  });
  // Keep the current page in view in a long sidebar, without moving the page itself.
  const sidebar = document.querySelector(".sidebar");
  const current = sidebar?.querySelector("a[aria-current]");
  if (sidebar && current) sidebar.scrollTop = Math.max(0, current.offsetTop - sidebar.clientHeight / 2);

  /* ── Copy buttons on code ─────────────────────────────── */
  for (const pre of document.querySelectorAll(".prose pre:not(.mermaid)")) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy";
    button.textContent = "Copy";
    button.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(pre.innerText.replace(/\nCopy$|\nCopied$/, ""));
        button.textContent = "Copied";
      } catch {
        button.textContent = "Select and copy";
      }
      setTimeout(() => (button.textContent = "Copy"), 1600);
    });
    pre.append(button);
  }

  /* ── On this page ─────────────────────────────── */
  const tocLinks = [...document.querySelectorAll(".toc a")];
  if (tocLinks.length && "IntersectionObserver" in window) {
    const byId = new Map(tocLinks.map((a) => [decodeURIComponent(a.hash.slice(1)), a]));
    const visible = new Set();
    const observer = new IntersectionObserver((entries) => {
      for (const entry of entries) entry.isIntersecting ? visible.add(entry.target.id) : visible.delete(entry.target.id);
      const first = [...byId.keys()].find((id) => visible.has(id));
      if (!first) return;
      for (const a of tocLinks) a.classList.toggle("is-active", a === byId.get(first));
    }, { rootMargin: "-72px 0px -60% 0px" });
    for (const id of byId.keys()) { const heading = document.getElementById(id); if (heading) observer.observe(heading); }
  }

  /* ── Search ─────────────────────────────── */
  const search = document.querySelector(".search");
  const input = search?.querySelector("input");
  const results = search?.querySelector(".search-results");
  const pages = window.FINLIO_SEARCH || [];
  const entries = pages.flatMap((p) => [
    { url: p.url, title: p.title, where: p.group, text: `${p.title} ${p.lead}` },
    ...p.headings.map((h) => ({ url: `${p.url}#${h.id}`, title: h.text, where: `${p.group} · ${p.title}`, text: `${h.text} ${p.title}` })),
  ]);
  let selected = 0;

  const escapeHtml = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const render = () => {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    const found = words.length
      ? entries.filter((e) => words.every((w) => e.text.toLowerCase().includes(w))).slice(0, 12)
      : pages.map((p) => ({ url: p.url, title: p.title, where: p.group }));
    selected = Math.min(selected, Math.max(found.length - 1, 0));
    results.innerHTML = found.length
      ? found.map((e, i) => `<a role="option" href="${base}${e.url}" aria-selected="${i === selected}"><small>${escapeHtml(e.where)}</small><span>${escapeHtml(e.title)}</span></a>`).join("")
      : `<p class="search-empty">Nothing matches “${escapeHtml(input.value)}”.</p>`;
  };
  const openSearch = () => { search.hidden = false; input.value = ""; selected = 0; render(); input.focus(); };
  const closeSearch = () => { search.hidden = true; };

  document.querySelector(".search-button")?.addEventListener("click", openSearch);
  search?.addEventListener("click", (event) => { if (event.target === search) closeSearch(); });
  input?.addEventListener("input", () => { selected = 0; render(); });
  input?.addEventListener("keydown", (event) => {
    const links = [...results.querySelectorAll("a")];
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      selected = (selected + (event.key === "ArrowDown" ? 1 : -1) + links.length) % Math.max(links.length, 1);
      links.forEach((a, i) => a.setAttribute("aria-selected", String(i === selected)));
      links[selected]?.scrollIntoView({ block: "nearest" });
    } else if (event.key === "Enter" && links[selected]) {
      event.preventDefault();
      location.href = links[selected].href;
    }
  });
  document.addEventListener("keydown", (event) => {
    const typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName || "");
    if (event.key === "Escape") { if (!search.hidden) closeSearch(); setMenu(false); }
    else if (!typing && (event.key === "/" || ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k"))) { event.preventDefault(); openSearch(); }
  });

  /* ── Diagrams, drawn from their Mermaid source in the theme's colours ─────────────────────────────── */
  const diagrams = [...document.querySelectorAll("pre.mermaid")];
  for (const d of diagrams) d.dataset.source = d.textContent;
  let mermaid;
  async function drawDiagrams() {
    if (!diagrams.length) return;
    try {
      mermaid ??= (await import("https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs")).default;
      // Finlio's palette, read from the page, so diagrams match the theme.
      const css = getComputedStyle(root);
      const v = (name) => css.getPropertyValue(name).trim();
      mermaid.initialize({
        startOnLoad: false,
        securityLevel: "strict",
        theme: "base",
        fontFamily: getComputedStyle(document.body).fontFamily,
        themeVariables: {
          darkMode: root.dataset.theme === "dark",
          background: v("--surface"),
          fontSize: "14px",
          primaryColor: v("--diagram-node"),
          primaryTextColor: v("--text"),
          primaryBorderColor: v("--line-strong"),
          secondaryColor: v("--diagram-node"),
          tertiaryColor: v("--diagram-cluster"),
          lineColor: v("--text-3"),
          textColor: v("--text-2"),
          clusterBkg: v("--diagram-cluster"),
          clusterBorder: v("--line-strong"),
          edgeLabelBackground: v("--surface"),
          actorBkg: v("--diagram-node"),
          actorBorder: v("--line-strong"),
          actorTextColor: v("--text"),
          actorLineColor: v("--line-strong"),
          signalColor: v("--text-2"),
          signalTextColor: v("--text"),
          labelBoxBkgColor: v("--diagram-node"),
          labelBoxBorderColor: v("--line-strong"),
          labelTextColor: v("--text"),
          loopTextColor: v("--text-2"),
          noteBkgColor: v("--primary-soft"),
          noteBorderColor: v("--primary"),
          noteTextColor: v("--text"),
          activationBkgColor: v("--surface-2"),
          activationBorderColor: v("--line-strong"),
        },
      });
      for (const d of diagrams) { d.removeAttribute("data-processed"); d.textContent = d.dataset.source; }
      await mermaid.run({ nodes: diagrams });
      // On phones, a diagram keeps its own width and scrolls sideways, rather than shrinking out of reading size.
      for (const svg of document.querySelectorAll(".diagram svg")) {
        const width = svg.viewBox?.baseVal?.width;
        if (width) svg.style.setProperty("--natural", `${Math.round(width)}px`);
      }
    } catch {
      // Offline or blocked: the diagram's source stays readable as text.
    }
  }
  drawDiagrams();
})();
