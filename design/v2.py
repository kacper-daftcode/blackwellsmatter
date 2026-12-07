"""v2 — DATASHEET. The reference sheet nobody published, on paper.

Light, typeset like a semiconductor data book: condensed heads, serif text,
ruled tables, highlighter over the measured numbers. The hero figure is a real
128-bit SASS word drawn as a register diagram.
"""
from __future__ import annotations

from content import Post, Site, text_of
from kit import (LIVE, SASS_WORDS, WORD_FIELDS, bitfield, esc, head_meta, href_in_version, nav_label,
                 prepare_body, switcher)

V = "v2"
# favicon: a register box with one field highlighted
ICON = ("<rect width='32' height='32' fill='#f3f0e8'/><rect x='4.5' y='9.5' width='23' height='13' fill='none' "
        "stroke='#141412' stroke-width='2'/><rect x='13' y='10.5' width='7' height='11' fill='#ffe14d'/>"
        "<path d='M12.5 9.5v13M20.5 9.5v13' stroke='#141412' stroke-width='2'/>")

# the reuse bits are drawn as one 3-bit field
_FIELDS = [f for f in WORD_FIELDS if f[2] not in ("A", "B", "C")] + \
          [(124, 122, "reuse", "reuse C·B·A = 001 → R12.reuse")]
_LABELS = {"Rc": "Rc = R76", "Rb": "Rb = R53", "Ra": "Ra = R12", "Rd": "Rd = R76", "opcode": "opcode = 0x225",
           "neg": "−"}


def _sass_line() -> str:
    """The specimen instruction with every token tied to its field in the diagram."""
    def tok(text: str, field: str) -> str:
        return f'<span class="f" data-f="{field}" tabindex="0">{esc(text)}</span>'
    return ("[B" + tok("------", "wait") + ":" + tok("R-", "rbar") + ":" + tok("W-", "wbar") + ":" + tok("Y", "Y")
            + ":" + tok("S01", "stall") + "] " + tok("IMAD.WIDE.U32", "opcode") + " " + tok("R76", "Rd") + ", "
            + tok("P1", "Pd") + ", " + tok("R12", "Ra") + tok(".reuse", "reuse") + ", " + tok("R53", "Rb") + ", "
            + tok("R76", "Rc") + " ;")


def _strip(home: str, depth: int) -> str:
    cards = "../" * (depth + 1) + "card.html"
    return f"""<header class="strip">
  <div class="sheet strip-in">
    <a class="brand" href="{home}">blackwellsmatter<span>.com</span></a>
    <nav aria-label="Primary">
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
  <div class="sheet foot-in">
    <div>{note}</div>
    <nav aria-label="Footer">{items}</nav>
  </div>
</footer>"""


def home(site: Site) -> str:
    latest = site.posts[0]
    word = SASS_WORDS[0][1]
    spec = next(p for p in site.posts if p.num == "003")   # the note the specimen line is printed in

    notes = []
    for p in site.posts:
        head, *rest = p.metric.split(" · ")
        extra = "".join(f"<span>{r}</span>" for r in rest)
        strip = f'\n      <pre class="strip">{p.strip}</pre>' if p.strip else ""
        notes.append(f"""  <a class="note" href="posts/{p.slug}.html">
    <div class="note-no"><b>#{p.num}</b><time datetime="{p.date}">{p.date}</time></div>
    <div class="note-main">
      <h3>{p.home_title}</h3>
      <p>{p.excerpt}</p>{strip}
      <div class="topic">{p.topic}</div>
    </div>
    <div class="note-val"><mark>{head}</mark>{extra}</div>
  </a>""")

    tools = "\n".join(
        f'  <a class="part" href="{esc(href_in_version(t.href, 0))}"><b>{t.name}</b><span>{t.desc}</span><i>{t.go}</i></a>'
        for t in site.tools)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_meta(site.title, site.description, LIVE, ICON)}
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#f3f0e8">
<link rel="preload" href="assets/fonts/serif-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/cond-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/mono-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="home">
<a class="skip" href="#notes">Skip to notes</a>
{_strip("index.html", 0)}

<main class="sheet">
<section class="title-block">
  <div class="tb-main">
    <p class="doc-kind">Bare-Metal NVIDIA Blackwell Notes</p>
    <h1>Blackwells<br>Matter</h1>
  </div>
  <dl class="tb-meta">
    <div><dt>Latest</dt><dd>#{latest.num} · {latest.date}</dd></div>
    <div><dt>Silicon</dt><dd>{site.coord[0]}</dd></div>
    <div><dt>Encoding</dt><dd>{site.coord[1]}</dd></div>
    <div><dt>Notes</dt><dd>{len(site.posts)} published</dd></div>
    <div><dt>Status</dt><dd class="live"><i></i>MEASURED</dd></div>
  </dl>
</section>

<section class="intro">
  <div class="intro-copy">
    <h2 class="h"><span>1</span>Description</h2>
    <p class="lede">{site.manifesto}</p>
    <div class="stamp" aria-hidden="true"><b>No NDA</b><span>silicon-verified only</span></div>
  </div>
  <figure class="word" data-word>
    <h2 class="h"><span>Fig. 1</span>One SASS instruction, all 128 bits</h2>
    <pre class="sass">{_sass_line()}</pre>
    <pre class="bits">{bitfield(word, _FIELDS, _LABELS)}</pre>
    <p class="readout" aria-live="polite" data-idle="0x{word:032x}">0x{word:032x}</p>
    <figcaption>The first line of the listing in <a href="posts/{spec.slug}.html">note #{spec.num}</a>, as <code>cubit</code>
      assembles it for SM120. Point at a field or an operand to read it.</figcaption>
  </figure>
</section>

<section id="notes">
  <h2 class="h"><span>2</span>{site.notes_label[0]}<em>{site.notes_label[1]}</em></h2>
{chr(10).join(notes)}
</section>

<section id="tools">
  <h2 class="h"><span>3</span>{site.tools_label[0]}<em>{site.tools_label[1]}</em></h2>
  <div class="parts-head" aria-hidden="true"><span>Part</span><span>Description</span><span>Source</span></div>
{tools}
</section>
</main>

{_foot(site.footer_note, site.footer_links, 0)}
{switcher(V, "index.html")}
<script src="assets/sheet.js" defer></script>
</body>
</html>
"""


def post(site: Site, p: Post) -> str:
    body, toc = prepare_body(p)
    keys = "\n".join(
        f'      <div class="key{" em" if t.em else ""}"><b>{t.val}</b><span class="k">{t.lbl}</span>'
        f'<span class="s">{t.sub}</span></div>'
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
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#f3f0e8">
<link rel="preload" href="../assets/fonts/serif-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../assets/fonts/cond-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../assets/fonts/mono-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/style.css">
</head>
<body class="post">
<a class="skip" href="#content">Skip to content</a>
{_strip("../index.html", 1)}

<main class="sheet">
<article>
  <header class="an-head">
    <div class="an-kicker"><span>{p.kicker[0]}</span><span>{p.kicker[1]}</span></div>
    <h1>{p.title}</h1>
    <p class="an-sub">{p.sub}</p>
    <div class="keys">
{keys}
    </div>
  </header>

  <div class="an-grid">
    <aside class="toc" aria-label="Contents">
      <div class="toc-title">#{p.num} · {p.date}</div>
      <ol>
{toc_items}
      </ol>
      <a class="toc-back" href="../index.html#notes">← all notes</a>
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
<script src="../assets/sheet.js" defer></script>
</body>
</html>
"""
