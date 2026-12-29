# POOLR Sandbox · Les ateliers du quartier

Ce petit programme affiche les places restantes dans des ateliers fictifs.
Les [issues](../../issues) servent à tester la création de tâches dans POOLR.

## Essayer en local

Depuis la racine du dépôt, avec Python 3.9 ou plus récent, sans dépendance externe :

```sh
python3 ateliers.py
python3 ateliers.py anomalies.csv
python3 -m unittest -v
```

Le premier fichier contient quatre ateliers. Le second permet de reproduire
des défauts volontaires : deux dates incorrectes et un atelier surréservé.
Les tests initiaux couvrent la lecture du CSV, le calcul des places et
l’affichage d’un atelier complet.

## Parcours à essayer dans POOLR

| Cas | Issues GitHub | Essai |
|---|---|---|
| Première contribution | [#1](../../issues/1) | Créer une tâche courte sur le pluriel de « place ». |
| Bug reproductible | [#2](../../issues/2) | Vérifier les places négatives avec `anomalies.csv`. |
| Prérequis | [#3](../../issues/3) → [#4](../../issues/4) → [#5](../../issues/5) | Créer les trois tâches, puis définir #3 comme prérequis de #4 et #4 comme prérequis de #5. |
| Découpage | [#6](../../issues/6) | Examiner la proposition de découpage du filtre et de l’export JSON. |
| Documentation | [#7](../../issues/7) | Proposer une contribution limitée au README. |
| Exclusion | [#8](../../issues/8) | Garder une question métier hors de la file des tâches. |

Dans **Mes projets → poolr-sandbox → Propositions**, inclure le label `poolr`
et exclure `question`. À la création du dépôt de démonstration, l’aperçu
attendu contient les issues **#1 à #7**. Pour cibler les contributions
simples, remplacer le label inclus par `good first issue` (#1, #3, #7).
