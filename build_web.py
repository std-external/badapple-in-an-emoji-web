#!/usr/bin/env python3
"""Build the Bad Apple web page whose payload really is a single emoji.

Reads src/badapple.py (the original emoji file), lifts the 🍎 character together
with every Unicode variation selector attached to it (that string *is* the whole
video + soundtrack, exactly as in the upstream repo), and drops it into page.html
where the page's own JavaScript decodes it back with LZMA-JS.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def extract_emoji():
    src = open(os.path.join(HERE, "src", "badapple.py"), encoding="utf-8-sig").read()
    m = re.search(r'exec\("(.*)"\.encode\(\'u32\'\)\[8::4\]\)', src, re.S)
    if not m:
        raise SystemExit("could not find the embedded emoji string")
    return m.group(1)


def main():
    emoji = extract_emoji()          # 🍎 + one variation selector per payload byte
    lzma_js = open(os.path.join(HERE, "node_modules", "lzma", "src", "lzma-d.js"), encoding="utf-8").read()

    html = open(os.path.join(HERE, "page.html"), encoding="utf-8").read()
    if "__EMOJI__" not in html or "__LZMA_JSON__" not in html:
        raise SystemExit("page.html is missing placeholders (unsubstituted template?)")
    html = html.replace("__EMOJI__", emoji)
    html = html.replace("__LZMA_JSON__", json.dumps(lzma_js))

    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "badapple.html")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", out, len(html), "chars /", len(html.encode("utf-8")), "bytes; emoji has", len(emoji), "code points")


if __name__ == "__main__":
    main()
