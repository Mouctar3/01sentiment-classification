"""Audit local en lecture seule du notebook de compréhension des données."""
import argparse
import json
import re
from pathlib import Path

SECTIONS = (
    "2.1", "2.2", "2.3", "2.4.1", "2.4.2", "2.4.3", "2.4.4",
    "2.4.5", "2.4.6", "2.4.7", "2.5", "2.6.1", "2.6.2", "2.6.3",
)
TITRE = re.compile(r"^\s*#{1,6}\s+(?:\*\*)?(2\.\d+(?:\.\d+)*)(?=\s|[.:—–)*-]|$)")

def audit(chemin):
    notebook = json.loads(chemin.read_text(encoding="utf-8-sig"))
    cellules = notebook["cells"]
    sections = {}
    courante = None
    erreurs = 0
    for numero, cellule in enumerate(cellules, 1):
        source = cellule.get("source", "")
        source = "".join(source) if isinstance(source, list) else source
        if cellule.get("cell_type") == "markdown":
            for ligne in source.splitlines():
                titre = TITRE.match(ligne)
                if titre:
                    courante = titre.group(1)
                    sections.setdefault(courante, {"debut": numero, "code": 0,
                        "executees": 0, "sorties": 0, "graphiques": 0, "erreurs": 0})
        if cellule.get("cell_type") != "code":
            continue
        sorties = cellule.get("outputs", [])
        nb_erreurs = sum(s.get("output_type") == "error" for s in sorties)
        erreurs += nb_erreurs
        if courante is not None:
            bilan = sections[courante]
            bilan["code"] += 1
            bilan["executees"] += cellule.get("execution_count") is not None
            bilan["sorties"] += bool(sorties)
            bilan["graphiques"] += sum(
                any(k.startswith("image/") for k in s.get("data", {}))
                for s in sorties)
            bilan["erreurs"] += nb_erreurs

    print(f"Notebook : {chemin.resolve()}")
    print(f"Cellules : {len(cellules)} | Sorties d'erreur : {erreurs}")
    for section in SECTIONS:
        # Une section parent peut être représentée par ses sous-sections.
        correspondances = [k for k in sections if k == section or k.startswith(section + ".")]
        if not correspondances:
            print(f"{section} : titre non détecté")
            continue
        bilans = [sections[k] for k in correspondances]
        print(f"{section} : cellule {min(b['debut'] for b in bilans)}"
              f" | code={sum(b['code'] for b in bilans)}"
              f" | exécutées={sum(b['executees'] for b in bilans)}"
              f" | sorties={sum(b['sorties'] for b in bilans)}"
              f" | images={sum(b['graphiques'] for b in bilans)}"
              f" | erreurs={sum(b['erreurs'] for b in bilans)}")
    print("Audit indicatif : les titres et sorties ne prouvent pas la validité scientifique.")
    print("Aucun fichier modifié, aucun texte de tweet affiché.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebook", nargs="?", type=Path,
        default=Path(__file__).resolve().parents[1] / "notebooks" / "01_data_understanding.ipynb")
    args = parser.parse_args()
    try:
        audit(args.notebook)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Audit impossible : {type(exc).__name__}. Vérifier le chemin et le format du notebook.\n")
