# badapple-in-an-emoji-web

**https://std-external.github.io/badapple-in-an-emoji-web/**

The whole Bad Apple!! video + soundtrack lives in one 🍎 emoji (from
[kevinlinxc/badapple-in-an-emoji](https://github.com/kevinlinxc/badapple-in-an-emoji)):
the apple is followed by 1,260,906 invisible Unicode variation selectors that
carry the payload. This page does not re-encode it — the play button IS that
emoji (its text node is the 🍎 plus every variation selector), and the page's
JavaScript unpacks it at load time:

1. variation selectors → bytes (`U+FE00..FE0F` = 0..15, `U+E0100+` = 16..255)
2. the bytes are the original program text `V='…' U='…'` → base-91 decode
3. `V` → LZMA (decoded in a Web Worker with LZMA-JS) → 80×30, 30 fps, 6573 frames
4. `U` → the 32 kbps HE-AAC soundtrack, played in sync

Controls: click the apple / Space to play & pause, ←/→ seek ±5 s, F fullscreen,
click the progress bar to jump.

Single self-contained file: `index.html` (~4.9 MB of text, ~1.7 MB gzipped).

## Rebuild

Needs `src/badapple.py` from the original repo and `npm i lzma@2.3.2`.

```
python3 build_web.py site/index.html
```

## Credits

Original idea and payload: [kevinlinxc/badapple-in-an-emoji](https://github.com/kevinlinxc/badapple-in-an-emoji).
"Bad Apple!!" by Alstroemeria Records / minami.
