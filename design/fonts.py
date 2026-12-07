#!/usr/bin/env python3
"""Fetch the open-source fonts used by the design versions and write lean WOFF2 subsets.

    pip install fonttools brotli
    python3 design/fonts.py

Only needed when the font set changes: the generated files are committed under
vN/assets/fonts/, and the page build (design/build.py) has no dependencies.

Every subset keeps the box-drawing, block-element and arrow ranges, because the
ASCII diagrams only line up when those glyphs come from the same face as the
letters around them. Glyphs no text face carries (✗ ✓ ○ ► ...) come from a small
DejaVu Sans Mono subset that sits behind each monospace stack.
"""
from __future__ import annotations

import io
import os
import shutil
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path(os.environ.get("FONT_CACHE", Path(tempfile.gettempdir()) / "bm-font-cache"))
GF = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

# Latin + the punctuation, maths, arrows, box drawing, blocks and shapes the notes use.
TEXT = ("U+0020-007E,U+00A0-00FF,U+0131,U+0152-0153,U+02C6,U+02DA,U+02DC,U+0394,U+03A9,U+03BC,U+03C0,"
        "U+2010-2015,U+2018-201E,U+2020-2022,U+2026,U+2030,U+2032-2033,U+2039-203A,U+2044,U+20AC,U+2122")
SYMBOLS = ("U+2190-2199,U+21B5,U+21D2,U+2212,U+2215,U+2219,U+221A,U+221E,U+2248,U+2260-2261,U+2264-2265,"
           "U+2318,U+23CE,U+2500-257F,U+2580-259F,U+25A0-25FF,U+2713,U+2717")

BOX = "U+2500-259F"

TEXT_FEATURES = ["ccmp", "locl", "kern", "mark", "mkmk", "liga", "tnum", "pnum", "lnum", "zero", "case", "frac"]
MONO_FEATURES = ["ccmp", "locl", "mark", "mkmk", "zero"]   # no coding ligatures: SASS stays literal

# (version, output name, source, axis limits, features, internal rename)
# IBM declares "Plex" a Reserved Font Name, so the Plex subsets are renamed inside the file (OFL 1.1 §3).
FONTS = [
    ("v1", "geist",              GF + "geist/Geist[wght].ttf",                         {"wght": (400, 700)}, TEXT_FEATURES, None),
    ("v1", "geist-mono",         GF + "geistmono/GeistMono[wght].ttf",                 {"wght": (400, 700)}, MONO_FEATURES, None),
    ("v2", "serif-400",          GF + "ibmplexserif/IBMPlexSerif-Regular.ttf",         None, TEXT_FEATURES, "BM Sheet Serif"),
    ("v2", "serif-400i",         GF + "ibmplexserif/IBMPlexSerif-Italic.ttf",          None, TEXT_FEATURES, "BM Sheet Serif"),
    ("v2", "serif-600",          GF + "ibmplexserif/IBMPlexSerif-SemiBold.ttf",        None, TEXT_FEATURES, "BM Sheet Serif"),
    ("v2", "cond-500",           GF + "ibmplexsanscondensed/IBMPlexSansCondensed-Medium.ttf",   None, TEXT_FEATURES, "BM Sheet Condensed"),
    ("v2", "cond-700",           GF + "ibmplexsanscondensed/IBMPlexSansCondensed-Bold.ttf",     None, TEXT_FEATURES, "BM Sheet Condensed"),
    ("v2", "mono-400",           GF + "ibmplexmono/IBMPlexMono-Regular.ttf",           None, MONO_FEATURES, "BM Sheet Mono"),
    ("v2", "mono-600",           GF + "ibmplexmono/IBMPlexMono-SemiBold.ttf",          None, MONO_FEATURES, "BM Sheet Mono"),
    # Plex draws box lines hair-thin; v2 borrows JetBrains Mono's (same 600-unit advance) for U+2500-259F
    ("v2", "box",                GF + "jetbrainsmono/JetBrainsMono[wght].ttf",         {"wght": 400}, [], None),
    ("v3", "jetbrains-mono",     GF + "jetbrainsmono/JetBrainsMono[wght].ttf",         {"wght": (400, 800)}, MONO_FEATURES, None),
    ("v3", "jetbrains-mono-italic", GF + "jetbrainsmono/JetBrainsMono-Italic[wght].ttf", {"wght": (400, 800)}, MONO_FEATURES, None),
]
LICENSES = {
    "v1": [("Geist, Geist Mono", GF + "geist/OFL.txt")],
    "v2": [("IBM Plex Serif, IBM Plex Sans Condensed, IBM Plex Mono (subset and renamed \"BM Sheet\")",
            GF + "ibmplexserif/OFL.txt"),
           ("JetBrains Mono (box.woff2: box-drawing and block glyphs only)", GF + "jetbrainsmono/OFL.txt")],
    "v3": [("JetBrains Mono", GF + "jetbrainsmono/OFL.txt")],
}
DEJAVU_NOTE = """symbols.woff2 is a subset of DejaVu Sans Mono (arrows, box drawing, shapes, dingbats).
DejaVu changes are in the public domain; the underlying Bitstream Vera glyphs are
Copyright (c) 2003 by Bitstream, Inc. All Rights Reserved, and free to use, copy, merge,
publish and distribute, see https://dejavu-fonts.github.io/License.html
"""


def fetch(url: str) -> Path:
    if not url.startswith("http"):
        return Path(url)
    CACHE.mkdir(parents=True, exist_ok=True)
    dest = CACHE / url.rsplit("/", 2)[-2] / url.rsplit("/", 1)[-1]
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        quoted = urllib.parse.quote(url, safe=":/")
        print(f"  fetch {url}")
        with urllib.request.urlopen(quoted) as r, open(dest, "wb") as f:
            shutil.copyfileobj(r, f)
    return dest


def build(src: Path, dest: Path, unicodes: str, features: list[str], limits=None, rename=None) -> int:
    font = TTFont(src)
    if limits and "fvar" in font:
        # round-trip through bytes: the subsetter wants a freshly compiled gvar
        buf = io.BytesIO()
        instancer.instantiateVariableFont(font, limits).save(buf)
        buf.seek(0)
        font = TTFont(buf)
    if rename:
        style = font["name"].getDebugName(2) or "Regular"
        for rec in font["name"].names:
            if rec.nameID in (1, 16):
                rec.string = rename
            elif rec.nameID in (4, 18):
                rec.string = f"{rename} {style}"
            elif rec.nameID == 6:
                rec.string = f"{rename}-{style}".replace(" ", "")
            elif rec.nameID == 3:
                rec.string = f"{rename} {style}; subset of {src.stem}"
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = features
    opts.hinting = False
    opts.desubroutinize = True
    opts.notdef_outline = True
    opts.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14, 16, 17]
    opts.drop_tables += ["DSIG", "FFTM"]
    sub = subset.Subsetter(opts)
    sub.populate(unicodes=subset.parse_unicodes(unicodes))
    sub.subset(font)
    dest.parent.mkdir(parents=True, exist_ok=True)
    font.save(dest)
    return dest.stat().st_size


def main() -> None:
    total = 0
    for version, name, url, limits, features, rename in FONTS:
        dest = ROOT / version / "assets" / "fonts" / f"{name}.woff2"
        size = build(fetch(url), dest, BOX if name == "box" else f"{TEXT},{SYMBOLS}", features, limits, rename)
        total += size
        print(f"{dest.relative_to(ROOT)!s:44s} {size / 1024:6.1f} kB")
    for version in ("v1", "v2", "v3"):
        fonts_dir = ROOT / version / "assets" / "fonts"
        size = build(Path(DEJAVU), fonts_dir / "symbols.woff2", SYMBOLS + ",U+00B7,U+2022", [], None, None)
        total += size
        print(f"{(fonts_dir / 'symbols.woff2').relative_to(ROOT)!s:44s} {size / 1024:6.1f} kB")
        parts = []
        for families, url in LICENSES[version]:
            parts.append(f"{families}\n{'=' * 72}\n{fetch(url).read_text(encoding='utf-8').strip()}\n")
        parts.append(f"DejaVu Sans Mono\n{'=' * 72}\n{DEJAVU_NOTE}")
        (fonts_dir / "LICENSE.txt").write_text("\n\n".join(parts), encoding="utf-8")
    print(f"total {total / 1024:.0f} kB")


if __name__ == "__main__":
    if not Path(DEJAVU).exists():
        sys.exit(f"missing {DEJAVU} (apt install fonts-dejavu-core)")
    main()
