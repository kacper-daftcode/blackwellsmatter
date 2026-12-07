"""Read the published site (index.html, posts/*.html) into plain data.

The live pages stay the single source of truth: nothing here is re-typed, the
text is sliced out of the existing HTML byte-for-byte, so every design version
carries exactly the published words.
"""
from __future__ import annotations

import html
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _one(pattern: str, text: str, what: str) -> re.Match:
    m = re.search(pattern, text, re.S)
    if not m:
        raise SystemExit(f"design/content.py: could not find {what}")
    return m


def text_of(fragment: str) -> str:
    """Plain text of an HTML fragment (for aria-labels, TOCs, <title>)."""
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def squash(fragment: str) -> str:
    """Collapse the source indentation of a prose fragment (never used on <pre>)."""
    return re.sub(r"\s+", " ", fragment).strip()


@dataclass
class Tile:
    val: str
    lbl: str
    sub: str
    em: bool


@dataclass
class Post:
    slug: str
    num: str            # "005"
    date: str           # "2026-12-05"
    # as listed on the home page
    topic: str
    metric: str
    home_title: str
    excerpt: str
    strip: str | None   # inline ASCII telemetry strip (raw <pre> inner HTML)
    # as published on the post page
    page_title: str
    kicker: tuple[str, str]
    title: str
    sub: str
    tiles: list[Tile]
    body: str           # raw HTML between the article header and the post nav
    nav: list[tuple[str, str]]         # (href, label)
    foot_links: list[tuple[str, str]]  # (href, label)


@dataclass
class Tool:
    name: str
    desc: str
    go: str
    href: str


@dataclass
class Site:
    title: str
    description: str
    manifesto: str      # inner HTML of the hero paragraph
    coord: list[str]    # the two small "coordinate" lines
    notes_label: tuple[str, str]
    tools_label: tuple[str, str]
    footer_note: str
    footer_links: list[tuple[str, str]]
    posts: list[Post]
    tools: list[Tool]


def _links(fragment: str) -> list[tuple[str, str]]:
    return [(m.group(1), squash(m.group(2)))
            for m in re.finditer(r'<a href="([^"]+)">(.*?)</a>', fragment, re.S)]


def _read_post(slug: str) -> dict:
    src = (ROOT / "posts" / f"{slug}.html").read_text(encoding="utf-8")
    head_m = _one(r'<header class="article-head">(.*?)</header>', src, f"{slug}: article head")
    head = head_m.group(1)
    kicker = re.findall(r"<span>(.*?)</span>",
                        _one(r'<div class="article-kicker">(.*?)</div>', head, f"{slug}: kicker").group(1), re.S)
    tiles = [Tile(val=m.group(2), lbl=m.group(3), sub=m.group(4), em=bool(m.group(1)))
             for m in re.finditer(
                 r'<div><div class="t-val( em)?">(.*?)</div><div class="t-lbl">(.*?)</div>'
                 r'<div class="t-sub">(.*?)</div></div>', head, re.S)]
    if len(kicker) != 2 or len(tiles) != 4:
        raise SystemExit(f"design/content.py: {slug}: unexpected header shape ({len(kicker)} kickers, {len(tiles)} tiles)")
    body = _one(r'\n(.*?)\n\s*<div class="post-nav">', src[head_m.end():], f"{slug}: body").group(1)
    if "<article" in body or "<header" in body or "</article>" in body:
        raise SystemExit(f"design/content.py: {slug}: body slice caught page chrome")
    nav = _links(_one(r'<div class="post-nav">(.*?)</div>', src, f"{slug}: post nav").group(1))
    foot = _links(_one(r'<div class="footer-links">(.*?)</div>', src, f"{slug}: footer links").group(1))
    return dict(
        page_title=html.unescape(_one(r"<title>(.*?)</title>", src, f"{slug}: <title>").group(1)),
        kicker=(squash(kicker[0]), squash(kicker[1])),
        title=squash(_one(r'<h1 class="article-title">(.*?)</h1>', head, f"{slug}: title").group(1)),
        sub=squash(_one(r'<p class="article-sub">(.*?)</p>', head, f"{slug}: sub").group(1)),
        tiles=tiles, body=body, nav=nav, foot_links=foot,
    )


def load() -> Site:
    idx = (ROOT / "index.html").read_text(encoding="utf-8")

    posts: list[Post] = []
    for m in re.finditer(r'<a class="post-item" href="posts/([^"]+)\.html">(.*?)</a>', idx, re.S):
        slug, item = m.group(1), m.group(2)
        strip = re.search(r'<pre class="ascii-strip">(.*?)</pre>', item, re.S)
        posts.append(Post(
            slug=slug,
            num=_one(r'<span class="post-num">#(\d+)</span>', item, f"{slug}: number").group(1),
            date=_one(r'<span class="post-num">.*?</span>\s*<span>(.*?)</span>', item, f"{slug}: date").group(1),
            topic=squash(_one(r'<span class="post-topic">(.*?)</span>', item, f"{slug}: topic").group(1)),
            metric=squash(_one(r'<span class="post-metric">(.*?)</span>', item, f"{slug}: metric").group(1)),
            home_title=squash(_one(r'<h2 class="post-title">(.*?)</h2>', item, f"{slug}: title").group(1)),
            excerpt=squash(_one(r'<p class="post-excerpt">(.*?)</p>', item, f"{slug}: excerpt").group(1)),
            strip=strip.group(1) if strip else None,
            **_read_post(slug),
        ))

    tools = [Tool(name=squash(m.group(2)), desc=squash(m.group(3)), go=squash(m.group(4)), href=m.group(1))
             for m in re.finditer(
                 r'<a class="tool-row" href="([^"]+)">\s*<span class="tool-name">(.*?)</span>\s*'
                 r'<span class="tool-desc">(.*?)</span>\s*<span class="tool-go">(.*?)</span>', idx, re.S)]

    labels = [tuple(squash(s) for s in re.findall(r"<span>(.*?)</span>", m.group(1), re.S))
              for m in re.finditer(r'<div class="sec-label">(.*?)</div>', idx, re.S)]
    footer = _one(r'<div class="footer-inner">\s*<div>(.*?)</div>\s*<div class="footer-links">(.*?)</div>',
                  idx, "footer")
    coord = _one(r'<div class="hero-coord">(.*?)</div>', idx, "hero coord").group(1)

    site = Site(
        title=html.unescape(_one(r"<title>(.*?)</title>", idx, "<title>").group(1)),
        description=html.unescape(_one(r'<meta name="description" content="([^"]*)"', idx, "description").group(1)),
        manifesto=squash(_one(r'<div class="hero-manifesto">\s*<p>(.*?)</p>', idx, "manifesto").group(1)),
        coord=[squash(s) for s in re.split(r"<br\s*/?>", coord)],
        notes_label=labels[0], tools_label=labels[1],
        footer_note=squash(footer.group(1)), footer_links=_links(footer.group(2)),
        posts=posts, tools=tools,
    )
    if len(site.posts) < 1 or len(site.tools) < 1 or len(labels) != 2:
        raise SystemExit("design/content.py: home page shape changed, extraction needs a look")
    return site


if __name__ == "__main__":
    s = load()
    print(s.title)
    print(" ", text_of(s.manifesto))
    print(" ", s.coord, s.notes_label, s.tools_label)
    for p in s.posts:
        print(f"#{p.num} {p.date} {p.slug}\n    home : {text_of(p.home_title)}\n    post : {text_of(p.title)}"
              f"\n    tiles: {[t.val for t in p.tiles]}  body={len(p.body)}b strip={'yes' if p.strip else 'no'}"
              f"\n    nav  : {p.nav}")
    for t in s.tools:
        print(f"  tool {t.name:14s} {t.go:9s} {t.href}")
    print(" ", s.footer_note, s.footer_links)
