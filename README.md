# badapple-in-an-emoji-web

The whole Bad Apple!! video + soundtrack that lives inside a single 🍎 emoji
(from [kevinlinxc/badapple-in-an-emoji](https://github.com/kevinlinxc/badapple-in-an-emoji))
rendered as a web page you can just open:

**https://std-external.github.io/badapple-in-an-emoji-web/**

- `index.html` — one self-contained file (~1.5 MB): both blobs from the emoji
  (LZMA-compressed 80×30 frame bits and the 32 kbps HE-AAC soundtrack), decoded
  in a Web Worker with [LZMA-JS](https://github.com/nmrugg/LZMA-JS), played on a
  canvas in sync with the audio.
- Controls: click the apple / Space to play & pause, ←/→ seek ±5 s, F fullscreen,
  click the progress bar to jump.
- `preview-idle.png`, `preview-play.png` — screenshots.

## Rebuild

Needs `src/badapple.py` from the original repo and `npm i lzma@2.3.2` (for
`node_modules/lzma/src/lzma-d.js`).

```
python3 build_web.py site/index.html
```

`build_web.py` unpacks the variation-selector-encoded program from
`src/badapple.py`, decodes the two base-91 blobs (`V` = LZMA frames, `U` = m4a),
and inlines them into `page.html` together with the LZMA decoder.

## Credits

Original idea and payload: [kevinlinxc/badapple-in-an-emoji](https://github.com/kevinlinxc/badapple-in-an-emoji).
"Bad Apple!!" by Alstroemeria Records / minami.
