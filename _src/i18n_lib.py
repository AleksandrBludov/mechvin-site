"""Shared helpers: find every translatable piece of the Ukrainian page.

A piece is a text node outside <script>/<style>, the value of alt / aria-label /
title / content, or a string inside JSON-LD — whenever it contains Cyrillic.
"""
import json
import re

CYR = re.compile(r"[А-Яа-яЁёІіЇїЄєҐґ']")
LETTERS = re.compile(r"[А-Яа-яЁёІіЇїЄєҐґ]")
ATTRS = ("alt", "aria-label", "title", "content")
TOKEN = re.compile(r"(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>|<[^>]+>)", re.S)
ATTR = re.compile(r'\b(%s)="([^"]*)"' % "|".join(ATTRS))


def _json_strings(value, out):
    if isinstance(value, str):
        if LETTERS.search(value):
            out.append(value)
    elif isinstance(value, list):
        for item in value:
            _json_strings(item, out)
    elif isinstance(value, dict):
        for item in value.values():
            _json_strings(item, out)


def pieces(html):
    """Yield (kind, text) for every translatable piece, in page order."""
    for part in TOKEN.split(html):
        if not part:
            continue
        if part.startswith("<script") and "application/ld+json" in part[:80]:
            body = part[part.index(">") + 1 : part.rindex("</script>")]
            found = []
            _json_strings(json.loads(body), found)
            for text in found:
                yield "json", text
        elif part.startswith("<script") or part.startswith("<style"):
            continue
        elif part.startswith("<"):
            for _, value in ATTR.findall(part):
                if LETTERS.search(value):
                    yield "attr", value
        else:
            text = part.strip()
            if LETTERS.search(text):
                yield "text", text


def translate(html, table, missing):
    """Return html with every piece replaced from table; collect gaps in missing."""

    def tr(text):
        if text in table:
            return table[text]
        missing.append(text)
        return text

    def tr_json(value):
        if isinstance(value, str):
            return tr(value) if LETTERS.search(value) else value
        if isinstance(value, list):
            return [tr_json(item) for item in value]
        if isinstance(value, dict):
            return {key: tr_json(item) for key, item in value.items()}
        return value

    out = []
    for part in TOKEN.split(html):
        if not part:
            continue
        if part.startswith("<script") and "application/ld+json" in part[:80]:
            open_tag = part[: part.index(">") + 1]
            body = part[len(open_tag) : part.rindex("</script>")]
            data = tr_json(json.loads(body))
            out.append(open_tag + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>")
        elif part.startswith("<script") or part.startswith("<style"):
            out.append(part)
        elif part.startswith("<"):
            out.append(ATTR.sub(lambda m: '%s="%s"' % (m.group(1), tr(m.group(2)) if LETTERS.search(m.group(2)) else m.group(2)), part))
        else:
            text = part.strip()
            if LETTERS.search(text):
                lead = part[: len(part) - len(part.lstrip())]
                tail = part[len(part.rstrip()) :]
                out.append(lead + tr(text) + tail)
            else:
                out.append(part)
    return "".join(out)
