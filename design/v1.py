"""v1 — EMISSION. Dark, dot-matrix, one live piece of art.

The hero is a dot-matrix schematic of the die; move the probe over it and the
dots resolve into the machine code printed in the notes. Every measured number
is set in the same dots.
"""
from __future__ import annotations

import json

from content import Post, Site, text_of
from kit import (CTRL, LIVE, SASS_WORDS, esc, head_meta, href_in_version, led, nav_label, prepare_body,
                 switcher)

V = "v1"
# favicon: a 3x3 dot matrix, one dot emitting
ICON = ("<rect width='32' height='32' rx='7' fill='#050506'/><g fill='#f5f5f2'>"
        + "".join(f"<circle cx='{x}' cy='{y}' r='3.1'/>" for x, y in
                  [(8, 8), (16, 8), (8, 16), (24, 16), (8, 24), (16, 24)])
        + "</g><circle cx='24' cy='24' r='3.1' fill='#4ee6a0'/>"
          "<g fill='#f5f5f2' opacity='.16'><circle cx='24' cy='8' r='3.1'/><circle cx='16' cy='16' r='3.1'/></g>")


def _listing() -> list[str]:
    """Text under the probe: each published SASS line, then its 128-bit word in hex and binary."""
    rows: list[str] = []
    for asm, word in SASS_WORDS:
        bits = f"{word:0128b}"
        nib = [bits[i:i + 4] for i in range(0, 128, 4)]
        rows += [
            f"{CTRL} {asm}",
            f"0x{word:032x}",
            " ".join(nib[:16]),
            " ".join(nib[16:]),
        ]
    return rows


def _top(home: str, depth: int) -> str:
    cards = "../" * (depth + 1) + "card.html"
    return f"""<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="{home}">blackwellsmatter<span>.com</span></a>
    <nav class="top-nav" aria-label="Primary">
      <a href="{home}#notes">notes</a>
      <a href="{home}#tools">tools</a>
      <a href="{cards}">cards</a>
    </nav>
    <div class="measured"><i></i>MEASURED</div>
  </div>
</header>"""


def _foot(note: str, links: list[tuple[str, str]], depth: int) -> str:
    items = "".join(f'<a href="{esc(href_in_version(h, depth))}">{t}</a>' for h, t in links)
    return f"""<footer class="foot">
  <div class="wrap foot-in">
    <div>{note}</div>
    <nav aria-label="Footer">{items}</nav>
  </div>
</footer>"""


def home(site: Site) -> str:
    notes = []
    for p in site.posts:
        t = p.tiles[0]
        strip = f'\n      <pre class="strip">{p.strip}</pre>' if p.strip else ""
        notes.append(f"""  <a class="note" href="posts/{p.slug}.html">
    <div class="note-id"><b>#{p.num}</b><time datetime="{p.date}">{p.date}</time></div>
    <div class="note-body">
      <h3>{p.home_title}</h3>
      <p>{p.excerpt}</p>{strip}
      <div class="topic">{p.topic}</div>
    </div>
    <div class="note-metric">
      {led(text_of(t.val))}
      <div class="lbl">{t.lbl}</div>
      <div class="sub">{t.sub}</div>
    </div>
  </a>""")

    tools = "\n".join(
        f'  <a class="tool" href="{esc(href_in_version(t.href, 0))}"><b>{t.name}</b><span>{t.desc}</span><i>{t.go}</i></a>'
        for t in site.tools)
    listing = json.dumps(_listing(), ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_meta(site.title, site.description, LIVE, ICON)}
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#050506">
<script>document.documentElement.className = "js"</script>
<link rel="preload" href="assets/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/geist-mono.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="home">
<a class="skip" href="#notes">Skip to notes</a>
{_top("index.html", 0)}

<main>
<section class="hero wrap">
  <div class="hero-copy">
    <h1 class="wordmark" aria-label="Blackwells Matter">
      {led("BLACKWELLS")}
      {led("MATTER")}
    </h1>
    <p class="manifesto">{site.manifesto}</p>
    <p class="coord">{"<br>".join(site.coord)}</p>
  </div>
  <figure class="die" data-die>
    <canvas aria-hidden="true"></canvas>
    <figcaption><span>rtx 5090 · 170 SM × 4 SMSP · schematic, not a die photo</span><span class="hint">move the probe: the dots are SASS</span></figcaption>
    <script type="application/json">{listing}</script>
  </figure>
</section>

<section class="sec wrap" id="notes">
  <div class="sec-head"><h2>{site.notes_label[0]}</h2><span>{site.notes_label[1]}</span></div>
{chr(10).join(notes)}
</section>

<section class="sec wrap" id="tools">
  <div class="sec-head"><h2>{site.tools_label[0]}</h2><span>{site.tools_label[1]}</span></div>
{tools}
</section>
</main>

{_foot(site.footer_note, site.footer_links, 0)}
{switcher(V, "index.html")}
<script src="assets/die.js" defer></script>
</body>
</html>
"""


def post(site: Site, p: Post) -> str:
    body, toc = prepare_body(p)
    tiles = "\n".join(
        f'      <div class="tile{" em" if t.em else ""}">{led(text_of(t.val))}'
        f'<div class="lbl">{t.lbl}</div><div class="sub">{t.sub}</div></div>'
        for t in p.tiles)
    toc_items = "\n".join(f'        <li><a href="#s{i}"><span>{i}</span>{esc(t)}</a></li>' for i, t in toc)
    nav = []
    for (href, label), side in zip(p.nav, ("prev", "next")):
        arrow, text = nav_label(label)
        nav.append(f'<a class="{side}" href="{esc(href)}"><i>{arrow}</i><span>{text}</span></a>')

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_meta(p.page_title, text_of(p.sub), f"{LIVE}posts/{p.slug}.html", ICON)}
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#050506">
<link rel="preload" href="../assets/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../assets/fonts/geist-mono.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/style.css">
</head>
<body class="post">
<a class="skip" href="#content">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
{_top("../index.html", 1)}

<main>
<article>
  <header class="post-head wrap">
    <a class="crumb" href="../index.html#notes">← all notes</a>
    <div class="kicker"><span>{p.kicker[0]}</span><span>{p.kicker[1]}</span></div>
    <h1>{p.title}</h1>
    <p class="sub">{p.sub}</p>
    <div class="tiles">
{tiles}
    </div>
  </header>

  <div class="post-grid wrap">
    <aside class="toc" aria-label="Contents">
      <div class="toc-title">#{p.num} · {p.date}</div>
      <ol>
{toc_items}
      </ol>
    </aside>
    <div class="prose" id="content">
{body}
      <nav class="post-nav" aria-label="More notes">
        {chr(10).join(nav)}
      </nav>
    </div>
  </div>
</article>
</main>

{_foot(f"blackwellsmatter.com · #{p.num} · {p.date}", p.foot_links, 1)}
{switcher(V, f"posts/{p.slug}.html")}
<script src="../assets/post.js" defer></script>
</body>
</html>
"""
