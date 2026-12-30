# OpenGalapagOS.github.io

**[GalapagOS](https://github.com/OpenGalapagOS/GalapagOS)를 소개하는 페이지입니다.**

[English](../../README.md) · **한국어**

> GalapagOS는 독립 구현입니다. Apple Inc.와 제휴하거나 그 보증, 후원을 받지 않습니다.
> [상표](#상표)를 참고하십시오.

## 무엇인가

HTML과 CSS로만 된 페이지이고, 영어(`/`)와 한국어(`/ko/`)가 있습니다. GitHub Pages가 `main` 의 루트를
그대로 보여 줍니다. 다른 사이트에서 불러오는 것이 없고, 페이지가 방문자에 대해 기록하는 것도 없습니다.

| 자리 | 하는 일 |
|---|---|
| `src/page.html` | 두 언어가 함께 쓰는 페이지입니다 |
| `src/en.toml`, `src/ko.toml` | 글입니다 |
| `build.py` | `index.html`, `ko/index.html`, 글꼴을 만듭니다 |
| `assets/` | 모양, 로고, 글꼴, 링크를 공유할 때 보이는 그림입니다 |

## 고치는 법

두 언어의 글을 함께 고친 다음 돌립니다.

```sh
python build.py            # 페이지를 만듭니다. Python 3.11이 필요합니다
python build.py --check    # 모두 최신인지 봅니다. fonttools와 brotli가 필요합니다
python -m http.server      # http://localhost:8000 에서 봅니다
```

`assets/sans.woff2` 에는 페이지에 나오는 글자만 들어 있습니다. `--check` 가 없는 글자를 말하면
[Pretendard](https://github.com/orioncactus/pretendard)로 다시 만듭니다.
`python build.py --font PretendardVariable.ttf`

일은 `develop` 브랜치에서 하고, `main` 은 PR로 받습니다.

## 라이선스

페이지와 그림은 [Apache-2.0](../../LICENSE)입니다. 글꼴은 Pretendard를 고친 것으로
[SIL Open Font License 1.1](../../assets/OFL.txt)을 따르고, 그 라이선스에 따라 다른 이름을 씁니다.

## 상표

Apple, Mac, macOS, iOS, iPadOS는 미국과 그 밖의 나라에 등록된 Apple Inc.의 상표입니다. iOS는 미국과 그
밖의 나라에서 Cisco의 상표이거나 등록 상표이며, 라이선스를 받아 쓰입니다. 여기서는 GalapagOS가 무엇과
호환되는지 말하는 데만 씁니다.
