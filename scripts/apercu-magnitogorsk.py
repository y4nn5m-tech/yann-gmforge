#!/usr/bin/env python3
"""L'aperçu privé de l'aide : les pages compilées de out/, reliées entre elles.

    python3 scripts/apercu-magnitogorsk.py

Écrit dans out/apercu/, avec les révisions, reliées par le sommaire. La page principale y devient index.html, et le lien vers
l'accueil du site disparaît : il n'existe pas dans l'aperçu.
"""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "out"
CIBLE = OUT / "apercu"
CIBLE.mkdir(exist_ok=True)
NOINDEX = '</title>\n<meta name="claude:search" content="noindex">'
for f in sorted(OUT.glob("aide-magnitogorsk*.html")):
    h = f.read_text(encoding="utf-8")
    h = re.sub(r'<a class="toc-home".*?</a>', "<span></span>", h, flags=re.S)
    h = h.replace('href="aide-magnitogorsk.html', 'href="index.html')
    h = h.replace('~aide-magnitogorsk"', '~index"')
    h = h.replace("</title>", NOINDEX, 1)
    h = h.replace("</nav>", '<a class="toc-page" href="revision-magnitogorsk.html">Révisions</a></nav>', 1)
    nom = "index.html" if f.stem == "aide-magnitogorsk" else f.name
    (CIBLE / nom).write_text(h, encoding="utf-8")
    print(CIBLE / nom)

h = (OUT / "revision-magnitogorsk.html").read_text(encoding="utf-8")
h = h.replace("</title>", NOINDEX, 1)
h = h.replace('<span class="marque">Magnitogorsk</span>',
              '<a class="marque" href="index.html">L’aide de jeu</a>', 1)
(CIBLE / "revision-magnitogorsk.html").write_text(h, encoding="utf-8")
(CIBLE / "page.css").write_bytes((OUT / "page.css").read_bytes())
print(CIBLE / "revision-magnitogorsk.html")
