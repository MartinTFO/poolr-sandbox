"""Affiche les places disponibles dans les ateliers du quartier."""

import csv
import sys
from pathlib import Path


def charger(chemin):
    with Path(chemin).open(encoding="utf-8", newline="") as fichier:
        return list(csv.DictReader(fichier))


def places(ligne):
    return int(ligne["capacite"]) - int(ligne["inscrits"])


def afficher(lignes):
    for ligne in lignes:
        reste = places(ligne)
        etat = "complet" if reste == 0 else f"{reste} place{'' if reste == 1 else 's'}"
        print(f'{ligne["date"]} | {ligne["atelier"]} | {etat}')


if __name__ == "__main__":
    afficher(charger(sys.argv[1] if len(sys.argv) > 1 else "ateliers.csv"))
