"""Pieces shared by the three design versions."""
from __future__ import annotations

import html
import re
import struct
from pathlib import Path

from content import ROOT, Post, text_of

LIVE = "https://blackwellsmatter.com/"
VERSIONS = ("v1", "v2", "v3")


def esc(s: str) -> str:
    return html.escape(s, quote=True)


# ---------------------------------------------------------------------------
# Real machine code for the art.
#
# These are the SASS lines printed in notes #003 and #004, assembled with
# cubit 0.2.0 against the public sm120 table:
#
#     cubit asm-text '[B------:R-:W-:Y:S01] IMAD.WIDE.U32 R76, P1, R12.reuse, R53, R76 ;'
#
# and decoded back (`cubit decode 0x…`) to confirm every word round-trips.
# ---------------------------------------------------------------------------
CTRL = "[B------:R-:W-:Y:S01]"
SASS_WORDS: list[tuple[str, int]] = [
    ("IMAD.WIDE.U32   R76, P1, R12.reuse, R53, R76 ;",       0x040fe2000782004c000000350c4c7225),
    ("IMAD.WIDE.U32   R68, P0, R12, R52, R68 ;",             0x000fe20007800044000000340c447225),
    ("IADD3.X         R86, PT, PT, RZ, RZ, RZ, P0, !PT ;",   0x000fe200007fe4ff000000ffff567210),
    ("IMAD.WIDE.U32.X R78, P1, R12.reuse, R55, R78, P1 ;",   0x040fe2000082044e000000370c4e7225),
    ("IADD3.X         R70, P2, PT, R70, R77, RZ, P2, !PT ;", 0x000fe2000175e4ff0000004d46467210),
    ("UMOV            UR6, 0x12f00000 ;",                    0x000fe2000000000012f0000000067882),
    ("UMOV            UR7, URZ ;",                           0x000fe20008000000000000ff00077c82),
]

# Bit fields of the first word above, exactly as `cubit decode` reports them
# (operand fields) plus the scheduling fields, whose positions were confirmed by
# assembling the same instruction under different control prefixes and diffing.
# (msb, lsb, short name, decoded meaning)
WORD_FIELDS: list[tuple[int, int, str, str]] = [
    (124, 124, "C", "Rc.reuse = 0"),
    (123, 123, "B", "Rb.reuse = 0"),
    (122, 122, "A", "Ra.reuse = 1 → R12.reuse"),
    (121, 116, "wait", "wait-barrier mask = 000000 → B------"),
    (115, 113, "rbar", "read barrier = 7 → R- (none)"),
    (112, 110, "wbar", "write barrier = 7 → W- (none)"),
    (109, 109, "Y", "yield = 1 → Y"),
    (108, 105, "stall", "stall = 1 → S01"),
    (83, 81, "Pd", "predicate out = 1 → P1"),
    (75, 75, "neg", "negate Rc = 0"),
    (71, 64, "Rc", "Rc = 0x4c → R76"),
    (39, 32, "Rb", "Rb = 0x35 → R53"),
    (31, 24, "Ra", "Ra = 0x0c → R12"),
    (23, 16, "Rd", "Rd = 0x4c → R76"),
    (15, 12, "guard", "guard = 7 → @PT (always)"),
    (11, 0, "opcode", "opcode = 0x225 → IMAD.WIDE"),
]


def bitfield(word: int, fields: list[tuple[int, int, str, str]], labels: dict[str, str] | None = None,
             per_row: int = 32) -> str:
    """A 128-bit word as an ASCII register diagram (inner HTML for a <pre>).

    One box per field, bit values underneath, two characters per bit. Named
    fields are wrapped in <span class="f" data-f="…" data-d="…"> so a page can
    highlight them; the stretches between them are fixed encoding bits.
    """
    labels = labels or {}
    cells: list[tuple[int, int, str, str]] = []
    pos = 127
    for msb, lsb, name, detail in sorted(fields, key=lambda f: -f[0]):
        if msb < pos:
            cells.append((pos, msb + 1, "", ""))
        cells.append((msb, lsb, name, detail))
        pos = lsb - 1
    if pos >= 0:
        cells.append((pos, 0, "", ""))

    lines: list[str] = []
    for hi in range(127, -1, -per_row):
        lo = hi - per_row + 1
        row = [(min(m, hi), max(l, lo), n, d) for m, l, n, d in cells if m >= lo and l <= hi]
        width = 2 * per_row + 1
        col = lambda b: 1 + 2 * (hi - b)                      # noqa: E731  column of bit b's digit

        ruler = [" "] * width
        def mark(text: str, start: int) -> None:
            if start >= 0 and start + len(text) <= width and all(c == " " for c in ruler[max(0, start - 1):start + len(text) + 1]):
                ruler[start:start + len(text)] = text
        mark(str(hi), 1)
        mark(str(lo), width - 1 - len(str(lo)))
        for m, l, n, _ in row:
            if n:
                mark(str(m), col(m))

        top, names, bits, bottom = "┌", "│", "│", "└"
        for i, (m, l, n, d) in enumerate(row):
            w = 2 * (m - l + 1) - 1
            last = i == len(row) - 1
            label = labels.get(n, n) if len(labels.get(n, n)) <= w else n
            digits = " ".join(f"{word >> b & 1}" for b in range(m, l - 1, -1))
            if n:
                tag = f'<span class="f" data-f="{esc(n)}" data-d="[{m}:{l}] {esc(d)}" tabindex="0">' if m != l else \
                      f'<span class="f" data-f="{esc(n)}" data-d="[{m}] {esc(d)}" tabindex="0">'
                names += f"{tag}{esc((' ' * ((w - len(label)) // 2) + label).ljust(w))}</span>"
                bits += f'<span class="f" data-f="{esc(n)}">{digits}</span>'
            else:
                names += " " * w
                bits += f'<span class="z">{digits}</span>'
            top += "─" * w + ("┐" if last else "┬")
            bottom += "─" * w + ("┘" if last else "┴")
            names += "│"
            bits += "│"
        lines += [f'<span class="n">{"".join(ruler).rstrip()}</span>', top, names, bits, bottom]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 5x7 dot-matrix lettering (rendered as SVG, lit and unlit dots).
# ---------------------------------------------------------------------------
_G = {
    "0": ".###./#...#/#..##/#.#.#/##..#/#...#/.###.",
    "1": "..#../.##../..#../..#../..#../..#../.###.",
    "2": ".###./#...#/....#/...#./..#../.#.../#####",
    "3": "#####/...#./..#../...#./....#/#...#/.###.",
    "4": "...#./..##./.#.#./#..#./#####/...#./...#.",
    "5": "#####/#..../####./....#/....#/#...#/.###.",
    "6": "..##./.#.../#..../####./#...#/#...#/.###.",
    "7": "#####/....#/...#./..#../.#.../.#.../.#...",
    "8": ".###./#...#/#...#/.###./#...#/#...#/.###.",
    "9": ".###./#...#/#...#/.####/....#/...#./.##..",
    "A": ".###./#...#/#...#/#####/#...#/#...#/#...#",
    "B": "####./#...#/#...#/####./#...#/#...#/####.",
    "C": ".###./#...#/#..../#..../#..../#...#/.###.",
    "D": "###../#..#./#...#/#...#/#...#/#..#./###..",
    "E": "#####/#..../#..../####./#..../#..../#####",
    "F": "#####/#..../#..../####./#..../#..../#....",
    "G": ".###./#...#/#..../#.###/#...#/#...#/.####",
    "H": "#...#/#...#/#...#/#####/#...#/#...#/#...#",
    "I": ".###./..#../..#../..#../..#../..#../.###.",
    "J": "..###/...#./...#./...#./...#./#..#./.##..",
    "K": "#...#/#..#./#.#../##.../#.#../#..#./#...#",
    "L": "#..../#..../#..../#..../#..../#..../#####",
    "M": "#...#/##.##/#.#.#/#.#.#/#...#/#...#/#...#",
    "N": "#...#/#...#/##..#/#.#.#/#..##/#...#/#...#",
    "O": ".###./#...#/#...#/#...#/#...#/#...#/.###.",
    "P": "####./#...#/#...#/####./#..../#..../#....",
    "Q": ".###./#...#/#...#/#...#/#.#.#/#..#./.##.#",
    "R": "####./#...#/#...#/####./#.#../#..#./#...#",
    "S": ".####/#..../#..../.###./....#/....#/####.",
    "T": "#####/..#../..#../..#../..#../..#../..#..",
    "U": "#...#/#...#/#...#/#...#/#...#/#...#/.###.",
    "V": "#...#/#...#/#...#/#...#/#...#/.#.#./..#..",
    "W": "#...#/#...#/#...#/#.#.#/#.#.#/#.#.#/.#.#.",
    "X": "#...#/#...#/.#.#./..#../.#.#./#...#/#...#",
    "Y": "#...#/#...#/#...#/.#.#./..#../..#../..#..",
    "Z": "#####/....#/...#./..#../.#.../#..../#####",
    "a": "...../...../.###./....#/.####/#...#/.####",
    "b": "#..../#..../#.##./##..#/#...#/#...#/####.",
    "c": "...../...../.###./#..../#..../#...#/.###.",
    "d": "....#/....#/.##.#/#..##/#...#/#...#/.####",
    "e": "...../...../.###./#...#/#####/#..../.###.",
    "f": "..##./.#..#/.#.../###../.#.../.#.../.#...",
    "g": "...../.####/#...#/#...#/.####/....#/.###.",
    "h": "#..../#..../#.##./##..#/#...#/#...#/#...#",
    "i": "..#../...../.##../..#../..#../..#../.###.",
    "k": "#..../#..../#..#./#.#../##.../#.#../#..#.",
    "l": ".##../..#../..#../..#../..#../..#../.###.",
    "m": "...../...../##.#./#.#.#/#.#.#/#...#/#...#",
    "n": "...../...../#.##./##..#/#...#/#...#/#...#",
    "o": "...../...../.###./#...#/#...#/#...#/.###.",
    "p": "...../...../####./#...#/####./#..../#....",
    "r": "...../...../#.##./##..#/#..../#..../#....",
    "s": "...../...../.###./#..../.###./....#/####.",
    "t": ".#.../.#.../###../.#.../.#.../.#..#/..##.",
    "u": "...../...../#...#/#...#/#...#/#..##/.##.#",
    "v": "...../...../#...#/#...#/#...#/.#.#./..#..",
    "w": "...../...../#...#/#...#/#.#.#/#.#.#/.#.#.",
    "x": "...../...../#...#/.#.#./..#../.#.#./#...#",
    "y": "...../...../#...#/#...#/.####/....#/.###.",
    "z": "...../...../#####/...#./..#../.#.../#####",
    ".": "...../...../...../...../...../.##../.##..",
    ",": "...../...../...../...../.##../..#../.#...",
    ":": "...../.##../.##../...../.##../.##../.....",
    "/": "...../....#/...#./..#../.#.../#..../.....",
    "%": "##.../##..#/...#./..#../.#.../#..##/...##",
    "+": "...../..#../..#../#####/..#../..#../.....",
    "-": "...../...../...../#####/...../...../.....",
    "|": "..#../..#../..#../..#../..#../..#../..#..",
    "^": "..#../.#.#./#...#/...../...../...../.....",
    "=": "...../...../#####/...../#####/...../.....",
    "#": ".#.#./.#.#./#####/.#.#./#####/.#.#./.#.#.",
    "×": "...../#...#/.#.#./..#../.#.#./#...#/.....",
    "·": "...../...../...../..#../...../...../.....",
}
_SPACE = 3  # columns


def _columns(text: str) -> list[int]:
    """Text → list of 7-bit column masks (bit r set = row r lit), proportional spacing."""
    cols: list[int] = []
    for i, ch in enumerate(text):
        if ch == " ":
            cols += [0] * _SPACE
            continue
        if ch not in _G:
            raise SystemExit(f"design/kit.py: no dot-matrix glyph for {ch!r} (in {text!r})")
        rows = _G[ch].split("/")
        glyph = [sum(1 << r for r in range(7) if rows[r][c] == "#") for c in range(5)]
        while glyph and glyph[0] == 0:
            glyph.pop(0)
        while glyph and glyph[-1] == 0:
            glyph.pop()
        if cols and text[i - 1] != " ":
            cols.append(0)
        cols += glyph
    return cols


def led(text: str, cls: str = "") -> str:
    """Dot-matrix lettering as inline SVG: one path of unlit dots, one of lit dots.

    Dots are zero-length dashes with round caps, so a whole word is two short
    path strings. Colours come from CSS (--led-on / --led-off).
    """
    cols = _columns(text)
    w = len(cols)
    off = "".join(f"M5,{5 + 10 * r}h{10 * (w - 1) + .1}" for r in range(7))
    on = []
    for r in range(7):
        c = 0
        while c < w:
            if cols[c] >> r & 1:
                start = c
                while c + 1 < w and cols[c + 1] >> r & 1:
                    c += 1
                on.append(f"M{5 + 10 * start},{5 + 10 * r}h{10 * (c - start) + .1}")
            c += 1
    klass = f"led {cls}".strip()
    return (f'<svg class="{klass}" viewBox="0 0 {10 * w} 70" role="img" aria-label="{esc(text)}">'
            f'<path class="off" d="{off}"/><path class="on" d="{"".join(on)}"/></svg>')


# ---------------------------------------------------------------------------
# Post bodies
# ---------------------------------------------------------------------------
def png_size(path: Path) -> tuple[int, int]:
    with open(path, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


def prepare_body(post: Post) -> tuple[str, list[tuple[str, str]]]:
    """Light, text-preserving touch-ups of a post body for the version templates.

    Returns (html, toc) where toc is [(index, plain title)]. Only attributes and
    wrappers change; the words, numbers and diagrams are passed through untouched.
    """
    body = post.body
    toc: list[tuple[str, str]] = []

    def h2(m: re.Match) -> str:
        toc.append((m.group(1), text_of(m.group(2))))
        return f'<h2 id="s{m.group(1)}"><span class="idx">{m.group(1)}</span> {m.group(2).strip()}</h2>'
    body = re.sub(r'<h2><span class="idx">(\d+)</span>(.*?)</h2>', h2, body, flags=re.S)

    def img(m: re.Match) -> str:
        name = m.group(1)
        w, h = png_size(ROOT / "assets" / "figs" / name)
        return (f'<img src="../../assets/figs/{name}" width="{w}" height="{h}" loading="lazy" '
                f'decoding="async" alt="{m.group(2)}">')
    body = re.sub(r'<img src="\.\./assets/figs/([^"]+)" alt="([^"]*)">', img, body)

    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # the one inline-styled footnote under a table becomes a class
    body = re.sub(r'<p style="font-size:12\.5px;[^"]*">', '<p class="footnote">', body)
    if "style=" in re.sub(r'<th style="width:\d+%;">', "", body):
        raise SystemExit(f"design/kit.py: {post.slug}: unexpected inline style in body")
    # Cloudflare's e-mail obfuscation mangles "ULP@1.0" style tokens; opt the body out.
    return f"<!--email_off-->\n{body}\n<!--/email_off-->", toc


def nav_label(label: str) -> tuple[str, str]:
    """'← #005 sm120 execution overlap' → ('←', '#005 sm120 execution overlap')."""
    label = label.strip()
    if label.startswith("←"):
        return "←", label[1:].strip()
    if label.endswith("→"):
        return "→", label[:-1].strip()
    return "", label


# ---------------------------------------------------------------------------
# Review chrome: jump between the versions of the page you are on.
# ---------------------------------------------------------------------------
_SWITCH_CSS = (
    ".vsw{position:fixed;right:14px;bottom:14px;z-index:2147483000;display:flex;align-items:center;gap:2px;"
    "padding:4px;border-radius:999px;background:#111;border:1px solid #3a3a3a;"
    "font:500 11px/1 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.04em;"
    "box-shadow:0 6px 24px rgba(0,0,0,.35)}"
    ".vsw span{color:#8a8a8a;padding:0 6px 0 9px}"
    ".vsw a{color:#d0d0d0;text-decoration:none;padding:6px 9px;border-radius:999px}"
    ".vsw a:hover{color:#fff;background:#262626}"
    ".vsw a[aria-current]{background:#f2f2f2;color:#111}"
    "@media print{.vsw{display:none}}"
)


def switcher(version: str, page: str) -> str:
    """`page` is the path inside a version: 'index.html' or 'posts/<slug>.html'."""
    up = "../" * (page.count("/") + 1)
    target = "" if page == "index.html" else page
    links = ""
    for v in VERSIONS:
        current = ' aria-current="page"' if v == version else ""
        links += f'<a href="{up}{v}/{target}"{current}>{v}</a>'
    return (f'<nav class="vsw" aria-label="Design versions"><span>design</span>{links}'
            f'<a href="{up}{target}" title="the current live design">live</a></nav>'
            f"<style>{_SWITCH_CSS}</style>")


def href_in_version(href: str, depth: int) -> str:
    """Re-base a link taken from the live pages for a page `depth` levels inside vN/.

    Notes and the home page exist in every version; the telemetry cards do not,
    so card links go up to the live card page.
    """
    if re.match(r"[a-z]+:", href) or href.startswith("#"):
        return href
    bare = href[3:] if href.startswith("../") else href
    if bare.startswith("card.html"):
        return "../" * (depth + 1) + bare
    return href


def head_meta(title: str, description: str, canonical: str, icon: str) -> str:
    """Tags every prototype page shares. Prototypes stay out of search indexes.

    `icon` is the inner markup of a 32x32 SVG, inlined as the favicon.
    """
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>{icon}</svg>"
    data = svg.replace("%", "%25").replace("#", "%23").replace("<", "%3C").replace(">", "%3E").replace('"', "'")
    return (f"<title>{esc(title)}</title>\n"
            f'<meta name="description" content="{esc(description)}">\n'
            f'<meta name="robots" content="noindex">\n'
            f'<link rel="canonical" href="{esc(canonical)}">\n'
            f'<link rel="icon" href="data:image/svg+xml,{data}">')
