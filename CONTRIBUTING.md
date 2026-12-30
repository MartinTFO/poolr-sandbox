# Contribuer

Depuis la racine du dépôt, avec Python 3.9 ou plus récent, sans dépendance externe.

## Exemple : reproduire une anomalie

Le fichier `anomalies.csv` contient un atelier surréservé (8 places, 10 inscrits).

```sh
python3 ateliers.py anomalies.csv
```

Résultat actuel, avec un nombre de places négatif sur la deuxième ligne :

```text
2027-02-29 | Gravure | 3 places
2027-03-02 | Peinture | -2 places
12/03/2027 | Cuisine | 8 places
2027-03-14 | Origami | 1 place
```

Avant de proposer une PR, lancez les tests :

```sh
python3 -m unittest -v
```
