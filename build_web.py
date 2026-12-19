#!/usr/bin/env python3
"""Build the single-file Bad Apple web page from the badapple-in-an-emoji payload.

Reads src/badapple.py (the emoji file), pulls the two variation-selector-encoded
blobs (V = LZMA-compressed 80x30 frame bits, U = m4a soundtrack), and inlines them
into page.html together with the LZMA-JS decoder, producing a standalone HTML file.
"""
import base64
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def extract_program():
    src = open(os.path.join(HERE, "src", "badapple.py"), encoding="utf-8-sig").read()
    m = re.search(r'exec\("(.*)"\.encode\(\'u32\'\)\[8::4\]\)', src, re.S)
    if not m:
        raise SystemExit("could not find the embedded emoji string")
    apple = m.group(1)
    prog = apple.encode("u32")[8::4].decode("latin1")
    i = prog.index("V='") + 3
    j = prog.index("'\nU='")
    V = prog[i:j]
    k = j + 5
    e = prog.index("'\n", k)
    U = prog[k:e]
    return V, U


A = bytes(c for c in range(1, 128) if c not in (10, 13, 39, 92))
B = len(A)
R = {c: i for i, c in enumerate(A)}


def decode_enc(s, n):
    s = s.encode()
    b = bytearray()
    for p in range(0, len(s), 15):
        v = 0
        for c in reversed(s[p:p + 15]):
            v = v * B + R[c]
        b += v.to_bytes(13, "big")
    return bytes(b[:n])


def main():
    V, U = extract_program()
    vbin = decode_enc(V, 194472)   # LZMA stream of the frame bits (decoded in the browser)
    ubin = decode_enc(U, 896661)   # m4a (HE-AAC 32k) soundtrack

    lzma_js = open(os.path.join(HERE, "node_modules", "lzma", "src", "lzma-d.js"), encoding="utf-8").read()
    html = open(os.path.join(HERE, "page.html"), encoding="utf-8").read()
    html = html.replace("__B64_V__", base64.b64encode(vbin).decode())
    html = html.replace("__B64_U__", base64.b64encode(ubin).decode())
    html = html.replace("__LZMA_JSON__", json.dumps(lzma_js))

    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "badapple.html")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", out, len(html), "bytes")
    print("frames lzma", len(vbin), "audio", len(ubin))


if __name__ == "__main__":
    main()
