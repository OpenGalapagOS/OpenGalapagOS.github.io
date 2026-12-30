"""Makes the pages from src/, and the font from the characters they use.

  python build.py                     index.html and ko/index.html
  python build.py --font <file.ttf>   the font too, from PretendardVariable.ttf (needs fonttools and brotli)
  python build.py --check             fails when a page is not what src/ gives, or the font lacks a character
"""
import html
import pathlib
import re
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent
PAGES = {"en": ROOT / "index.html", "ko": ROOT / "ko/index.html"}
FONT = ROOT / "assets/sans.woff2"
FAMILY = "OpenGalapagOS Sans"  # Pretendard's licence reserves its name for the unchanged font
ORG = "https://github.com/OpenGalapagOS/"
# The fork of AppKit is to be renamed. GitHub sends the old name on to the new one, and not the other way.
REPOSITORIES = {"AppKit": "darling-cocotron"}
EDGES = [
    "M0 60C300 10 520 70 800 40S1250 10 1440 50V90H0Z",
    "M0 30C260 70 560 10 860 34S1280 74 1440 28V90H0Z",
    "M0 56C340 20 620 66 900 50S1240 8 1440 40V90H0Z",
    "M0 26C240 60 600 60 820 30S1260 30 1440 58V90H0Z",
    "M0 50C320 74 540 14 880 30S1300 66 1440 34V90H0Z",
    "M0 34C280 8 640 64 940 56S1290 22 1440 46V90H0Z",
]


def layer(n, item, tags):
    parts = "".join(
        f'<li><a href="{ORG}{REPOSITORIES.get(name, name)}">{name}<small>{tags[kind]}</small></a></li>' for name, kind in item["parts"]
    )
    return f"""    <li class="layer l{n + 1}">
      <svg class="edge" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true"><path d="{EDGES[n]}"/></svg>
      <div class="wrap rise">
        <h3>{item['name']}</h3>
        <div><p>{item['text']}</p>{f'<ul>{parts}</ul>' if parts else ''}</div>
      </div>
    </li>"""


def step(item):
    return f"""      <li class="{item['state']} rise"><span>{item['label']}</span><h3>{item['name']}</h3><p>{item['text']}</p></li>"""


def page(lang):
    text = tomllib.loads((ROOT / f"src/{lang}.toml").read_text("utf-8"))
    text["layers"] = "\n".join(layer(n, item, text["tags"]) for n, item in enumerate(text["layers"]))
    text["steps"] = "\n".join(step(item) for item in text["steps"])
    used = set()

    def fill(match):
        used.add(match[1])
        return text[match[1]]

    made = re.sub(r"\{\{(\w+)\}\}", fill, (ROOT / "src/page.html").read_text("utf-8"))
    left = set(text) - used - {"tags"}
    if left:
        raise SystemExit(f"src/{lang}.toml: not on the page: {', '.join(sorted(left))}")
    return made


def characters(pages):
    seen = {chr(c) for c in range(0x20, 0x7F)}
    for made in pages:
        body = re.sub(r"<(script|style)\b.*?</\1>|<[^>]+>", " ", made, flags=re.S)
        seen |= set(html.unescape(body))
    return {c for c in seen if c.isprintable()}


def make_font(source, wanted):
    from fontTools import subset
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer

    font = instancer.instantiateVariableFont(TTFont(source), {"wght": (400, 700)})
    options = subset.Options()
    options.flavor = "woff2"
    options.name_IDs = ["*"]
    options.layout_features = ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk", "tnum"]
    tool = subset.Subsetter(options)
    tool.populate(unicodes=[ord(c) for c in wanted])
    tool.subset(font)
    for record in font["name"].names:
        if record.nameID in (1, 3, 4, 6, 16, 25):
            record.string = FAMILY.replace(" ", "") if record.nameID in (3, 6, 25) else FAMILY
    subset.save_font(font, str(FONT), options)


def main(args):
    pages = {lang: page(lang) for lang in PAGES}
    wanted = characters(pages.values())
    if args == ["--check"]:
        wrong = [str(PAGES[k].relative_to(ROOT)) for k, made in pages.items() if PAGES[k].read_text("utf-8") != made]
        if wrong:
            raise SystemExit(f"not what src/ gives, run build.py: {', '.join(wrong)}")
        from fontTools.ttLib import TTFont

        missing = {c for c in wanted if ord(c) not in TTFont(FONT).getBestCmap()}
        if missing:
            raise SystemExit(f"the font lacks {''.join(sorted(missing))}: run build.py --font")
        print("the pages and the font are up to date")
        return
    for lang, made in pages.items():
        PAGES[lang].parent.mkdir(exist_ok=True)
        PAGES[lang].write_text(made, "utf-8")
    if len(args) == 2 and args[0] == "--font":
        make_font(args[1], wanted)


if __name__ == "__main__":
    main(sys.argv[1:])
