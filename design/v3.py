"""v3 — TTY. The blog as a terminal session.

One monospace face at one size on a character grid, amber phosphor by default
(p cycles amber, green, white). The art is lettering: a block-character banner.
Notes read like a listing and can be driven from the keyboard.
"""
from __future__ import annotations

from content import Post, Site, text_of
from kit import LIVE, esc, head_meta, href_in_version, nav_label, prepare_body, switcher

V = "v3"
# favicon: a block cursor at a prompt
ICON = ("<rect width='32' height='32' rx='5' fill='#0c0903'/>"
        "<path d='M6 10l6 6-6 6' fill='none' stroke='#ffb000' stroke-width='3.2'/>"
        "<rect x='16' y='8' width='10' height='16' fill='#ffb000'/>")

# figlet "ANSI Shadow" (wide screens) and "Calvin S" (phones), generated once with pyfiglet
BANNER_BIG = """\
██████╗ ██╗      █████╗  ██████╗██╗  ██╗██╗    ██╗███████╗██╗     ██╗     ███████╗
██╔══██╗██║     ██╔══██╗██╔════╝██║ ██╔╝██║    ██║██╔════╝██║     ██║     ██╔════╝
██████╔╝██║     ███████║██║     █████╔╝ ██║ █╗ ██║█████╗  ██║     ██║     ███████╗
██╔══██╗██║     ██╔══██║██║     ██╔═██╗ ██║███╗██║██╔══╝  ██║     ██║     ╚════██║
██████╔╝███████╗██║  ██║╚██████╗██║  ██╗╚███╔███╔╝███████╗███████╗███████╗███████║
╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝ ╚══╝╚══╝ ╚══════╝╚══════╝╚══════╝╚══════╝
███╗   ███╗ █████╗ ████████╗████████╗███████╗██████╗
████╗ ████║██╔══██╗╚══██╔══╝╚══██╔══╝██╔════╝██╔══██╗
██╔████╔██║███████║   ██║      ██║   █████╗  ██████╔╝
██║╚██╔╝██║██╔══██║   ██║      ██║   ██╔══╝  ██╔══██╗
██║ ╚═╝ ██║██║  ██║   ██║      ██║   ███████╗██║  ██║
╚═╝     ╚═╝╚═╝  ╚═╝   ╚═╝      ╚═╝   ╚══════╝╚═╝  ╚═╝"""
BANNER_SMALL = """\
╔╗ ╦  ╔═╗╔═╗╦╔═╦ ╦╔═╗╦  ╦  ╔═╗  ╔╦╗╔═╗╔╦╗╔╦╗╔═╗╦═╗
╠╩╗║  ╠═╣║  ╠╩╗║║║║╣ ║  ║  ╚═╗  ║║║╠═╣ ║  ║ ║╣ ╠╦╝
╚═╝╩═╝╩ ╩╚═╝╩ ╩╚╩╝╚═╝╩═╝╩═╝╚═╝  ╩ ╩╩ ╩ ╩  ╩ ╚═╝╩╚═"""

# set the saved phosphor before first paint
PH_BOOT = ("<script>try{var p=localStorage.getItem('bm-phosphor');"
           "if(p)document.documentElement.dataset.ph=p}catch(e){}</script>")


def _bar(home: str, depth: int, extra: str = "") -> str:
    cards = "../" * (depth + 1) + "card.html"
    return f"""<header class="bar">
  <div class="tty bar-in">
    <a class="brand" href="{home}">blackwellsmatter<span>.com</span></a>
    <nav aria-label="Primary">
      <a href="{home}#notes">notes</a>
      <a href="{home}#tools">tools</a>
      <a href="{cards}">cards</a>
    </nav>{extra}
    <button class="ph" type="button" data-ph aria-label="Change phosphor colour" title="phosphor (p)">amber</button>
    <span class="measured"><i>●</i> MEASURED</span>
  </div>
</header>"""


def _foot(note: str, links: list[tuple[str, str]], depth: int, keys: str) -> str:
    items = " ".join(f'<a href="{esc(href_in_version(h, depth))}">{t}</a>' for h, t in links)
    return f"""<footer class="tty foot">
  <p class="keys" aria-hidden="true">{keys}</p>
  <div class="colophon"><span>{note}</span><nav aria-label="Footer">{items}</nav></div>
</footer>
<div class="help" hidden role="dialog" aria-label="Keyboard shortcuts"></div>"""


def home(site: Site) -> str:
    notes = []
    for p in site.posts:
        strip = f'\n      <pre class="strip">{p.strip}</pre>' if p.strip else ""
        notes.append(f"""    <li><a class="note" href="posts/{p.slug}.html">
      <span class="meta"><b>#{p.num}</b><time datetime="{p.date}">{p.date}</time><span class="topic">{p.topic}</span><span class="metric">{p.metric}</span></span>
      <strong class="title"><span>{p.home_title}</span></strong>
      <span class="excerpt">{p.excerpt}</span>{strip}
    </a></li>""")
    tools = "\n".join(
        f'    <li><a class="tool" href="{esc(href_in_version(t.href, 0))}"><b>{t.name}</b><span>{t.desc}</span><i>{t.go}</i></a></li>'
        for t in site.tools)
    keys = ("<kbd>j</kbd> <kbd>k</kbd> move · <kbd>enter</kbd> open · <kbd>/</kbd> filter · "
            "<kbd>p</kbd> phosphor · <kbd>?</kbd> keys")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_meta(site.title, site.description, LIVE, ICON)}
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0c0903">
{PH_BOOT}
<link rel="preload" href="assets/fonts/jetbrains-mono.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="home">
<a class="skip" href="#notes">Skip to notes</a>
{_bar("index.html", 0)}

<main class="tty">
<h1 class="sr">{esc(site.title)}</h1>
<div class="banner" role="img" aria-label="Blackwells Matter">
<pre class="big" aria-hidden="true">{BANNER_BIG}</pre>
<pre class="small" aria-hidden="true">{BANNER_SMALL}</pre>
</div>

<section class="motd">
  <p class="cmd"><span class="ps">$</span> cat README</p>
  <p class="out">{site.manifesto}</p>
  <p class="out dim">{" — ".join(site.coord)}</p>
</section>

<section id="notes">
  <p class="cmd"><span class="ps">$</span> ls -lt notes/ <span class="aside"># {site.notes_label[1]}</span></p>
  <p class="filter" hidden><label><span class="ps">/</span><input type="search" autocomplete="off" spellcheck="false" aria-label="Filter notes"></label><span class="count"></span></p>
  <ol class="notes">
{chr(10).join(notes)}
  </ol>
</section>

<section id="tools">
  <p class="cmd"><span class="ps">$</span> ls tools/ <span class="aside"># {site.tools_label[1]}</span></p>
  <ul class="tools">
{tools}
  </ul>
</section>

<p class="cmd end" aria-hidden="true"><span class="ps">$</span> <span class="cursor">█</span></p>
</main>

{_foot(site.footer_note, site.footer_links, 0, keys)}
{switcher(V, "index.html")}
<script src="assets/tty.js" defer></script>
</body>
</html>
"""


def post(site: Site, p: Post) -> str:
    body, toc = prepare_body(p)
    tiles = "\n".join(
        f'    <div class="tile{" em" if t.em else ""}"><b>{t.val}</b><span class="k">{t.lbl}</span>'
        f'<span class="s">{t.sub}</span></div>'
        for t in p.tiles)
    toc_items = "".join(f'<li><a href="#s{i}"><span>{i}</span> {esc(t)}</a></li>' for i, t in toc)
    nav = []
    for (href, label), side in zip(p.nav, ("prev", "next")):
        arrow, text = nav_label(label)
        nav.append(f'<a class="{side}" href="{esc(href)}" data-key="{"[" if side == "prev" else "]"}">'
                   f'<i>{arrow}</i><span>{text}</span></a>')
    progress = '\n    <span class="prog" aria-hidden="true"></span>'
    keys = ("<kbd>[</kbd> <kbd>]</kbd> prev/next note · <kbd>u</kbd> all notes · <kbd>t</kbd> contents · "
            "<kbd>p</kbd> phosphor · <kbd>?</kbd> keys")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_meta(p.page_title, text_of(p.sub), f"{LIVE}posts/{p.slug}.html", ICON)}
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0c0903">
{PH_BOOT}
<link rel="preload" href="../assets/fonts/jetbrains-mono.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/style.css">
</head>
<body class="post">
<a class="skip" href="#content">Skip to content</a>
{_bar("../index.html", 1, progress)}

<main class="tty">
<article>
  <header class="head">
    <p class="cmd"><span class="ps">$</span> cat notes/{p.num} <span class="aside"># {p.date}</span></p>
    <p class="kicker"><span>{p.kicker[0]}</span><span>{p.kicker[1]}</span></p>
    <h1>{p.title}</h1>
    <p class="sub">{p.sub}</p>
    <div class="tiles">
{tiles}
    </div>
    <details class="toc">
      <summary>contents</summary>
      <ol>{toc_items}</ol>
    </details>
  </header>

  <div class="prose" id="content">
{body}
  </div>

  <nav class="post-nav" aria-label="More notes">
    {chr(10).join(nav)}
  </nav>
</article>
<p class="cmd end" aria-hidden="true"><span class="ps">$</span> <span class="cursor">█</span></p>
</main>

{_foot(f"blackwellsmatter.com · #{p.num} · {p.date}", p.foot_links, 1, keys)}
<a class="up" href="../index.html#notes" data-key="u" hidden>all notes</a>
{switcher(V, f"posts/{p.slug}.html")}
<script src="../assets/tty.js" defer></script>
</body>
</html>
"""
