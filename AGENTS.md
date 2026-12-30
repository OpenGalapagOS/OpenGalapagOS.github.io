# AGENTS.md

Guidance for working in this repository.

The rules are those of GalapagOS: read
[its `AGENTS.md` on `develop`](https://github.com/OpenGalapagOS/GalapagOS/blob/develop/AGENTS.md)
first. This file has only what is different here.

- **Branches:** `main` and `develop`. A change on `main` is public within minutes.
- **The page says only what is so today.** Check it against the "Status" of the repositories, and change
  the date under the steps with it. What is planned is written as planned.
- **Both languages change together**, in `src/en.toml` and `src/ko.toml`. `index.html` and
  `ko/index.html` are made by `build.py` and are not edited.
- **Nothing of Apple's is on it:** no logo, product picture, font, SF Symbol or copied text, and nothing
  that could make a visitor take it for Apple's site. The line that says so stays at the top and the
  bottom.
- **Nothing is loaded from another site.**
