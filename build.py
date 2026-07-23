#!/usr/bin/env python3
"""Resolve __TOKEN__ placeholders in index.template.html -> index.html (real asset paths)."""
import re, sys

TOKENS = {
    "__PATTERN__":    "assets/pattern.png",
    "__BGSVG__":      "assets/bg.svg",            # retained (single fixed-length bg) though tile is used
    "__HERO__":       "assets/hero-diag.png",
    "__TILE1__":      "assets/Group_5.svg",
    "__TILE2__":      "assets/Group_6.svg",
    "__TILE3__":      "assets/Group_7.svg",
    "__XICON__":      "assets/Group_1410097920.svg",
    "__TAG_HIW_Y__":  "assets/Group_15.svg",
    "__BTN_Y__":      "assets/Group_3.svg",
    "__BETIFY__":     "assets/Betify_Logo_Original.svg",
    "__BP__":         "assets/logo-basepulse.png",
    "__FKN__":        "assets/logo-fkn.png",
}

src = open("index.template.html", encoding="utf-8").read()
for tok, path in TOKENS.items():
    src = src.replace(tok, path)

leftover = re.findall(r"__[A-Z0-9_]+__", src)
if leftover:
    print("WARNING unresolved tokens:", sorted(set(leftover)), file=sys.stderr)

open("index.html", "w", encoding="utf-8").write(src)
print("index.html written", len(src), "bytes;", "no unresolved tokens" if not leftover else "SEE WARNING")
