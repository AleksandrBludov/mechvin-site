"""Build the Russian landing ru/index.html from the Ukrainian index.html.

    python3 _src/build_ru.py           # write ru/index.html
    python3 _src/build_ru.py --check   # exit 1 if ru/index.html is stale

The Ukrainian page is the source. Every piece of Ukrainian text (text nodes,
alt / aria-label / title / content, JSON-LD strings) must have a translation in
_src/ru.json. If index.html gets new text, the build stops and lists what to
translate, so the Russian page never ships half-Ukrainian.
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from i18n_lib import pieces, translate  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAY = "https://play.google.com/store/apps/details?id=com.expansecode.mechvin"


def swap(html, old, new, count=None):
    found = html.count(old)
    if found == 0 or (count is not None and found != count):
        raise SystemExit(f"build_ru: expected {count or 'some'} × {old!r}, found {found}")
    return html.replace(old, new)


def build():
    source = (ROOT / "index.html").read_text(encoding="utf-8")
    table = json.loads((ROOT / "_src" / "ru.json").read_text(encoding="utf-8"))

    missing = []
    html = translate(source, table, missing)
    if missing:
        listed = "\n".join(f"  {text}" for text in dict.fromkeys(missing))
        raise SystemExit(f"build_ru: no Russian for these pieces of index.html — add them to _src/ru.json:\n{listed}")

    html = swap(html, '<html lang="uk">', '<html lang="ru">', 1)
    html = swap(html, '<link rel="canonical" href="https://mech.vin/">', '<link rel="canonical" href="https://mech.vin/ru/">', 1)
    html = swap(html, '<meta property="og:url" content="https://mech.vin/">', '<meta property="og:url" content="https://mech.vin/ru/">', 1)
    html = swap(html, '<meta property="og:locale" content="uk_UA">', '<meta property="og:locale" content="ru_UA">', 1)
    # JSON-LD: this page is its own WebPage and FAQPage; the site and the app stay shared.
    html = swap(html, '"@id":"https://mech.vin/#webpage","url":"https://mech.vin/"', '"@id":"https://mech.vin/ru/#webpage","url":"https://mech.vin/ru/"', 1)
    html = swap(html, '"inLanguage":"uk","isPartOf":{"@id":"https://mech.vin/#website"}', '"inLanguage":"ru","isPartOf":{"@id":"https://mech.vin/#website"}', 1)
    html = swap(html, '"@id":"https://mech.vin/#faq"', '"@id":"https://mech.vin/ru/#faq"', 1)
    # Language switch: the Russian link is the current page.
    html = swap(html, '<a href="/" hreflang="uk" lang="uk" aria-current="page">UA</a><a href="/ru/" hreflang="ru" lang="ru">RU</a>',
                '<a href="/" hreflang="uk" lang="uk">UA</a><a href="/ru/" hreflang="ru" lang="ru" aria-current="page">RU</a>', 1)
    # Links to the Russian versions of the sister sites.
    html = swap(html, 'href="https://mechorbit.com/ua', 'href="https://mechorbit.com/ru')
    html = swap(html, 'href="https://book.vin/ua"', 'href="https://book.vin/ru"')
    html = swap(html, 'href="/ua/privacy-policy"', 'href="/ru/privacy-policy"')
    html = swap(html, f'href="{PLAY}"', f'href="{PLAY}&amp;hl=ru"')
    # The page lives one folder down.
    html = swap(html, 'src="img/', 'src="/img/')

    leftover = sorted({text for _, text in pieces(html) if re.search("[ІіЇїЄєҐґ]", text)})
    if leftover:
        raise SystemExit("build_ru: Ukrainian letters left in ru/index.html:\n" + "\n".join(f"  {t}" for t in leftover))
    if re.search(r'(?:src|href)="img/', html):
        raise SystemExit("build_ru: relative img/ path left — it breaks under /ru/")
    return html


def main():
    html = build()
    target = ROOT / "ru" / "index.html"
    if "--check" in sys.argv:
        current = target.read_text(encoding="utf-8") if target.exists() else ""
        if current != html:
            raise SystemExit("build_ru: ru/index.html is stale — run python3 _src/build_ru.py")
        print("build_ru: ru/index.html is up to date")
        return
    target.write_text(html, encoding="utf-8")
    print(f"build_ru: wrote {target.relative_to(ROOT)} ({len(html.encode())} bytes)")


if __name__ == "__main__":
    main()
