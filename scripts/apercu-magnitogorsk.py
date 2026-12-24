#!/usr/bin/env python3
"""L'aperçu privé de l'aide : les pages compilées de out/, reliées entre elles.

    python3 scripts/apercu-magnitogorsk.py

Écrit dans out/apercu/. La page principale y devient index.html, et le lien vers
l'accueil du site disparaît : il n'existe pas dans l'aperçu.
"""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "out"
CIBLE = OUT / "apercu"
CIBLE.mkdir(exist_ok=True)
for f in sorted(OUT.glob("aide-magnitogorsk*.html")):
    if f.stem == "aide-magnitogorsk-acte1":
        continue
    h = f.read_text(encoding="utf-8")
    h = re.sub(r'<a class="toc-home".*?</a>', "<span></span>", h, flags=re.S)
    h = h.replace('href="aide-magnitogorsk.html', 'href="index.html')
    h = h.replace("</title>", '</title>\n<meta name="claude:search" content="noindex">', 1)
    nom = "index.html" if f.stem == "aide-magnitogorsk" else f.name
    (CIBLE / nom).write_text(h, encoding="utf-8")
    print(CIBLE / nom)
