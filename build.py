#!/usr/bin/env python3
"""Build the two pages from santa.src.html.

organizer.html keeps the <!--org--> and /*org*/ blocks (draw names, copy messages).
index.html (the family page) keeps the <!--fam--> and /*fam*/ blocks: it can only reveal a match.
Run: python3 build.py
"""
import re, pathlib

here = pathlib.Path(__file__).parent
src = (here / "santa.src.html").read_text()

def keep(text, keep_tag, drop_tag):
    for a, b in (("<!--%s-->", "<!--/%s-->"), ("/*%s*/", "/*/%s*/")):
        o, c = a % drop_tag, b % drop_tag
        text = re.sub(re.escape(o) + ".*?" + re.escape(c), "", text, flags=re.S)
        text = text.replace(a % keep_tag, "").replace(b % keep_tag, "")
    return text

(here / "organizer.html").write_text(keep(src, "org", "fam"))
(here / "index.html").write_text(keep(src, "fam", "org"))
print("built index.html (family) and organizer.html")
