# OpenGalapagOS.github.io

**The page that introduces [GalapagOS](https://github.com/OpenGalapagOS/GalapagOS).**

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

**English** · [한국어](docs/locales/README_ko.md)

> GalapagOS is an independent implementation. It is not affiliated with, endorsed by or
> sponsored by Apple Inc. See [Trademarks](#trademarks).

## What it is

Plain HTML and CSS, in English (`/`) and Korean (`/ko/`). GitHub Pages shows the root of `main` as it
is. Nothing is loaded from another site, and nothing about a visitor is recorded by the page.

| Path | What it is |
|---|---|
| `src/page.html` | the page, once for both languages |
| `src/en.toml`, `src/ko.toml` | the text |
| `build.py` | makes `index.html`, `ko/index.html` and the font |
| `assets/` | the style, the logo, the font and the pictures shown when a link is shared |

## Changing it

Change the text in both languages, then:

```sh
python build.py            # the pages. It needs Python 3.11
python build.py --check    # is everything up to date? It needs fonttools and brotli
python -m http.server      # look at it on http://localhost:8000
```

`assets/sans.woff2` has only the characters the pages use. When `--check` names a missing one, make it
again with `python build.py --font PretendardVariable.ttf`, from
[Pretendard](https://github.com/orioncactus/pretendard).

Work happens on the `develop` branch, and `main` gets it through a pull request.

## License

[Apache-2.0](LICENSE) for the page and its drawings. The font is a changed copy of Pretendard under
the [SIL Open Font License 1.1](assets/OFL.txt), which asks that such a copy has another name.

## Trademarks

Apple, Mac, macOS, iOS and iPadOS are trademarks of Apple Inc., registered in the U.S. and other
countries. iOS is a trademark or registered trademark of Cisco in the U.S. and other countries and is
used under license. They are used here only to say what GalapagOS is compatible with.
