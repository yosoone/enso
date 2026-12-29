#!/usr/bin/env python3
"""Write the scrolls into index.html, and write sitemap.xml, from assets/works.json.

    python3 sitemap.py

Run it after every change to assets/works.json, before release.py. It stops, and changes
nothing, if a picture is missing. Never edit sitemap.xml, or the parts of index.html
between the 'start' and 'end' comments, by hand.
"""
import html
import json
import re
import struct
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
SITE = "https://enso.yoso.one/"


def size(path):
    """Width and height of a .jpg or an (alpha) .webp picture."""
    d = path.read_bytes()
    if d[:4] == b"RIFF" and d[12:16] == b"VP8X":
        return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
    if d[:2] == b"\xff\xd8":
        i = 2
        while i < len(d):
            marker, length = d[i + 1], struct.unpack(">H", d[i + 2:i + 4])[0]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", d[i + 5:i + 9])
                return w, h
            i += 2 + length
    sys.exit(f"{path.name}: use a .jpg, or a .webp with a transparent background")


def main():
    works = json.loads((ROOT / "assets/works.json").read_text(encoding="utf-8"))
    missing = [w[k] for w in works for k in ("scroll", "paper") if not (ROOT / "images" / w[k]).exists()]
    if missing:
        sys.exit("Missing from images/: " + ", ".join(missing))
    e = html.escape
    wall, close, urls = [], [], []
    for n, w in enumerate(works):
        meta = ", ".join(x for x in (w.get("year"), w.get("medium")) if x)
        alt = f'{w["title"]}: {w["alt"]}. {w["medium"]} by Yoso'
        sw, sh = size(ROOT / "images" / w["scroll"])
        pw, ph = size(ROOT / "images" / w["paper"])
        size_line = f'<br>{e(w["size"])}' if w.get("size") else ""
        status_line = f'<br>{e(w["status"])}' if w.get("status") else ""
        offer_line = (f'    <p class="offer"><a class="button" href="{e(w["offer"])}?work={quote(w["title"] + " (" + w["ref"] + ")")}">Make an offer</a>'
                      f'<span>Opens the contact form on the Shinsei site, with the reference {e(w["ref"])} filled in.</span></p>\n'
                      if w.get("offer") else "")
        first = ' fetchpriority="high"' if n == 0 else ""
        wall.append(
            f'<a class="hung" href="#{w["id"]}"><img src="images/{w["scroll"]}" alt="{e(alt)}" '
            f'width="{sw}" height="{sh}"{first}><span class="label">{e(w["title"])}</span></a>')
        close.append(
            f'<section class="closer" id="{w["id"]}" aria-labelledby="{w["id"]}-h">\n'
            f'  <img src="images/{w["paper"]}" alt="{e(w["title"])}, close up: the ink circle on its paper" '
            f'width="{pw}" height="{ph}" loading="lazy">\n'
            f'  <div>\n    <h2 id="{w["id"]}-h">{e(w["title"])}</h2>\n'
            f'    <p class="label">{e(meta)}{size_line}{status_line}</p>\n    <p>{e(w["note"])}</p>\n{offer_line}  </div>\n</section>')
        urls += [w["scroll"], w["paper"]]
    page = ROOT / "index.html"
    text = page.read_text(encoding="utf-8")
    for name, parts in (("wall", wall), ("close", close)):
        text, n = re.subn(rf"(<!-- {name}:start[^>]*-->\n).*?(<!-- {name}:end -->)",
                          lambda m: m[1] + "\n".join(parts) + "\n" + m[2], text, flags=re.S)
        if n != 1:
            sys.exit(f"index.html has lost its {name}:start or {name}:end comment")
    page.write_text(text, encoding="utf-8")
    images = "".join(f"\n    <image:image><image:loc>{SITE}images/{u}</image:loc></image:image>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"  <url>\n    <loc>{SITE}</loc>{images}\n  </url>\n</urlset>\n", encoding="utf-8")
    print(f"{len(works)} works written to index.html and sitemap.xml.")


if __name__ == "__main__":
    main()
