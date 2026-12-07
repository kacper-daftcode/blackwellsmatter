#!/usr/bin/env python3
"""Build the design explorations (v1/, v2/, v3/) from the published pages.

    python3 design/build.py            # all versions
    python3 design/build.py v2         # just one

Standard library only. Each version is a module (design/v1.py ...) exposing
home(site) and post(site, post); its CSS, JS and fonts live in vN/assets/ and
are edited in place. Text is never re-typed here: design/content.py slices it
out of index.html and posts/*.html, so the versions always match what is live.
"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import content  # noqa: E402
from kit import VERSIONS  # noqa: E402


def main(argv: list[str]) -> None:
    wanted = [v for v in argv if v in VERSIONS] or list(VERSIONS)
    site = content.load()
    for name in wanted:
        try:
            mod = importlib.import_module(name)
        except ModuleNotFoundError:
            print(f"{name}: no design/{name}.py yet, skipped")
            continue
        out = content.ROOT / name
        (out / "posts").mkdir(parents=True, exist_ok=True)
        pages = {"index.html": mod.home(site)}
        for p in site.posts:
            pages[f"posts/{p.slug}.html"] = mod.post(site, p)
        for rel, text in pages.items():
            (out / rel).write_text(text, encoding="utf-8")
        print(f"{name}: {len(pages)} pages, {sum(len(t.encode()) for t in pages.values()) / 1024:.0f} kB")


if __name__ == "__main__":
    main(sys.argv[1:])
