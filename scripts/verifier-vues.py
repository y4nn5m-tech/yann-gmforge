#!/usr/bin/env python3
"""Dit quelles pages de l'aide et quelles fiches de révision relire.

    python3 scripts/verifier-vues.py <scénario>
    python3 scripts/verifier-vues.py <scénario> --relu <vue> [--relu <vue>]
    python3 scripts/verifier-vues.py <scénario> --relu tout

La préparation fait foi ; l'aide et les fiches en sont des vues. `preparation/<s>/vues.md` cite, pour
chaque vue, les sections dont elle se tire, et `vues.json` garde l'empreinte de chacune à la dernière
relecture. Une empreinte qui a changé : la vue est à relire. Le script ne corrige rien, et ne voit pas
deux sections de la préparation qui se contredisent.

Sort en code 1 s'il reste une vue à relire, un renvoi cassé, ou une vue absente de la table.
"""

import argparse
import hashlib
import importlib.util
import json
import re
import runpy
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("index", RACINE / "scripts/verifier-index.py")
index = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(index)


def empreinte(texte):
    """Insensible aux retours à la ligne : recouper un paragraphe ne change rien au fond."""
    return hashlib.sha256(re.sub(r"\s+", " ", texte).strip().encode()).hexdigest()[:12]


def lire_table(dossier):
    """{vue: {renvoi: empreinte actuelle, ou None si le renvoi est cassé}}"""
    table, vue = {}, None
    for ligne in (dossier / "vues.md").read_text(encoding="utf-8").splitlines():
        if ligne.startswith("### "):
            vue = ligne[4:].strip()
            table[vue] = {}
        elif vue and (m := index.RENVOI.search(ligne)):
            cible, plage = index.resoudre(dossier, m)
            if plage is None:
                table[vue][m.group(0)] = None
                continue
            lignes = cible.read_text(encoding="utf-8").splitlines()
            table[vue][m.group(0)] = empreinte("\n".join(lignes[plage[0] - 1 : plage[1]]))
    return table


def vues_existantes(scenario):
    vues = set()
    for rep in sorted((RACINE / "src").glob("aide-*")):
        fragments = sorted(rep.glob("*.md"))
        if fragments and re.search(
            rf'^livret:\s*"?{re.escape(scenario)}"?\s*$',
            fragments[0].read_text(encoding="utf-8"),
            re.M,
        ):
            vues |= {f"{rep.name}/{f.stem}" for f in fragments}
    # Un seul scénario a des fiches de révision, et son titre le nomme.
    donnees = runpy.run_path(str(RACINE / "scripts/revision_donnees.py"))
    if scenario in donnees["TITRE"].lower():
        for cle, module in donnees["MODULES"].items():
            vues |= {f"revision/{cle}/{f['id']}" for f in module["fiches"]}
        vues |= {f"revision/schemas/{cle}" for cle in donnees["SCHEMAS"]}
    return vues


def controler(table, relues, existantes):
    cassees = [(v, r) for v, rs in table.items() for r, e in rs.items() if e is None]
    absentes = sorted(existantes - {v for v, rs in table.items() if rs})
    perdues = sorted(set(table) - existantes)
    a_relire = {
        v: [r for r, e in rs.items() if e and relues.get(v, {}).get(r) != e]
        for v, rs in table.items()
    }
    a_relire = {v: rs for v, rs in a_relire.items() if rs}
    for v, r in cassees:
        print(f"CASSÉ     {v} — {r}")
    for v in absentes:
        print(f"SANS SOURCE  {v} — à ajouter dans vues.md")
    for v in perdues:
        print(f"DISPARUE  {v} — à retirer de vues.md")
    for v, rs in a_relire.items():
        print(f"À RELIRE  {v}")
        for r in rs:
            print(f"            {r}")
    print(
        f"{len(table)} vues : {len(a_relire)} à relire, {len(cassees)} renvois cassés, "
        f"{len(absentes)} sans source, {len(perdues)} disparues"
    )
    return not (cassees or absentes or perdues or a_relire)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("scenario")
    parser.add_argument("--relu", action="append", default=[], metavar="VUE")
    args = parser.parse_args()
    dossier = RACINE / "preparation" / args.scenario
    if not (dossier / "vues.md").exists():
        sys.exit(f"Pas de vues.md dans {dossier}")
    memoire = dossier / "vues.json"
    relues = json.loads(memoire.read_text(encoding="utf-8")) if memoire.exists() else {}
    table = lire_table(dossier)
    if args.relu:
        choisies = list(table) if args.relu == ["tout"] else args.relu
        if inconnues := [v for v in choisies if v not in table]:
            sys.exit(f"Vue inconnue : {', '.join(inconnues)}")
        relues.update({v: {r: e for r, e in table[v].items() if e} for v in choisies})
        relues = {v: relues[v] for v in table if v in relues}
        texte = json.dumps(relues, ensure_ascii=False, indent=1)
        memoire.write_text(texte + "\n", encoding="utf-8")
    sys.exit(0 if controler(table, relues, vues_existantes(args.scenario)) else 1)


if __name__ == "__main__":
    main()
