# Lab pandas, Polars et DuckDB avec Docker Compose : une question sur des données posée de trois façons

[English](README.md) | [Français](README.fr.md) | [Español](README.es.md) | [日本語](README.ja.md) | [Deutsch](README.de.md)

[![check](https://github.com/mitsurutech/lab-dataframes-lab/actions/workflows/check.yml/badge.svg)](https://github.com/mitsurutech/lab-dataframes-lab/actions/workflows/check.yml)

Un **lab d'analyse de données** prêt à l'emploi pour la classe, issu de la [plateforme d'apprentissage MitsuruTech](https://mitsurutech.co.uk/fr/learning), où les écoles, lycées et universités donnent à chaque élève ses propres bases de données, conteneurs et terminal dans le navigateur. Chaque élève reçoit un Python avec trois outils de données côte à côte, **pandas**, **Polars** et **DuckDB**, un fichier de données, un trimestre de ventes inventées aux trois comptoirs de la cafétéria d'un établissement, et de courts scripts qui lui posent la même question avec chaque outil : combien chaque comptoir a-t-il encaissé ? Un dernier script interroge les trois et vérifie que leurs réponses concordent.

C'est un seul fichier `docker-compose`, `compose.yaml`, et il fonctionne de la même façon sur votre propre machine que sur la plateforme, où chaque élève reçoit une copie privée sans accès à internet. Rien n'est téléchargé en dehors de l'unique image épinglée.

## Ce qu'il contient

Un seul service, `data`, sur [`ghcr.io/mitsurutech/dataframes-python`](https://github.com/mitsurutech/dataframes-python-image), une image à nous construite publiquement à partir de l'image officielle de Python 3.12, avec pandas, Polars, DuckDB et PyArrow installés depuis PyPI avec des empreintes vérifiées. Il tourne sous un compte sans privilèges avec 512 Mo de mémoire. Le point d'entrée écrit chaque fichier dans son dossier de travail à partir d'un texte fixe ; `src/` contient les mêmes fichiers à lire, et `test/check.sh` vérifie qu'ils sont identiques.

- `sales.csv`, créé au démarrage du lab par `make_data.py` à partir d'une graine fixe, si bien que chaque copie contient les mêmes 6 000 lignes (day, counter, item, qty et pence). Les montants sont en pence entiers, donc un total est exact dans chaque outil.
- `look.py`, un premier coup d'œil au fichier avec pandas.
- `ask_pandas.py`, `ask_polars.py` et `ask_duckdb.py`, la même question avec chaque outil : les pence encaissés par chaque comptoir.
- `compare.py`, qui interroge les trois, trie les réponses et vérifie qu'elles concordent.
- `make_data.py`, qui a créé le fichier et en crée un plus grand sur demande.
- `week.csv`, une semaine d'une nouvelle caisse, avec des trous et un prix tapé en livres, et quatre scripts qui le lisent : `show_types.py` (le type que chaque outil donne à chaque colonne), `dates.py`, `naive_sum.py` et `clean_sum.py`, pour la leçon du module sur les types et les valeurs manquantes.

## Ce qu'il montre

```bash
docker exec data python3 look.py
```

pandas lit le fichier dans un DataFrame de 6 000 lignes et 5 colonnes.

```bash
docker exec data python3 compare.py
```

Regrouper par comptoir et totaliser les pence donne Main hall 665060, Sports hall 399670 et Library 262910 dans les trois outils, et la dernière ligne est `all three agree`. Les outils listent les comptoirs dans des ordres différents, et l'ordre de DuckDB peut changer d'une exécution à l'autre, donc la vérification compare des paires triées et jamais l'ordre d'affichage des lignes. `docker exec data python3 make_data.py 200000 big.csv` crée un fichier plus grand du même genre.

## Sur la plateforme

La plateforme donne à chaque élève sa propre copie d'un lab, dans le navigateur, avec un terminal à côté. Le terminal n'a pas Python, il atteint donc celui du lab avec `docker exec data`.

**Pour l'essayer :** ouvrez la [page des conteneurs](https://mitsurutech.co.uk/container), trouvez ce lab dans **Sample labs** et appuyez sur Start. Un compte gratuit est nécessaire.

**Pour le donner en travail à une classe :**

1. Dans votre module, créez une tâche de type **Lab** et choisissez **In a GitHub repository**.
2. Indiquez `https://github.com/mitsurutech/lab-dataframes-lab` avec la branche `main`. Le fichier compose est celui par défaut, `compose.yaml`. Faites d'abord un fork du dépôt si vous voulez le modifier, par exemple pour ajouter un script qui pose une question à vous.
3. Publiez. La copie de chaque élève part du commit que vous avez publié, donc une modification ultérieure ici ne change pas un lab déjà donné.

**Ce qu'il faut demander :** une question de leur choix (par exemple quel article a rapporté le plus à la Library) posée avec les trois outils, les trois réponses et une phrase sur la façon dont ils ont vérifié que les réponses concordent. Rien n'est noté automatiquement.

La [page du manuel sur le lab dataframes](https://mitsurutech.co.uk/fr/help/lab-dataframes-lab) et son [guide des labs en conteneur](https://mitsurutech.co.uk/fr/help/labs) couvrent le reste. La leçon de base associée est [DataFrame Basics](https://mitsurutech.co.uk/fr/resources/basics/dataframe-basics). Pas encore de compte d'établissement ? [La première année est gratuite](https://mitsurutech.co.uk/fr/pricing) jusqu'à 50 élèves, et [l'inscription](https://mitsurutech.co.uk/signup) ne demande qu'une adresse e-mail.

## Sur votre propre machine

Il vous faut Docker avec le plugin Compose.

```bash
docker compose up -d
docker compose exec data python3 compare.py
```

Supprimez-le avec `docker compose down`.

## Ce qui ne marche pas dans un lab

Le lab n'a pas accès à internet, donc rien ne peut y être installé ni téléchargé. **Rien n'est enregistré** : arrêter le lab oublie chaque fichier, donc un élève copie son travail avant de l'arrêter. Le commentaire en tête de `compose.yaml` dit ce qu'est le lab et ce qu'il faut rendre.

## Vérifier le lab

`test/check.sh` démarre le lab comme l'exécuteur de la plateforme démarre chaque service (toutes les capacités retirées, `no-new-privileges`, une limite de processus, une limite de mémoire et aucun accès à internet), puis vérifie ce que cette page promet : les fichiers, les premières lignes, le premier coup d'œil de pandas à l'identique, les totaux des trois outils (les lignes de Polars et DuckDB comme un ensemble, puisque leur ordre change), `all three agree` et le fichier plus grand. Il nécessite Docker et s'exécute à chaque push, c'est le badge en haut.

```bash
test/check.sh
```

## Licence

Cette œuvre est sous licence [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr). Vous pouvez la partager et l'adapter pour apprendre et enseigner, à condition de créditer Mitsuru Technologies Ltd, de ne pas en faire un usage commercial et de partager ce que vous en tirez sous la même licence. Le texte complet est dans le fichier `LICENSE`.

Les outils de l'image gardent la licence de leurs propres projets : pandas BSD-3-Clause, Polars et DuckDB MIT, PyArrow Apache-2.0. Le [dépôt de l'image](https://github.com/mitsurutech/dataframes-python-image) liste chaque paquet qu'elle contient.

## À propos

Conçu par [Mitsuru Technologies](https://mitsurutech.co.uk/fr) pour la [plateforme d'apprentissage MitsuruTech](https://mitsurutech.co.uk/fr/learning) : Python, Java, Go, Node, SQL et Linux dans le navigateur pour les écoles et les lycées, avec des labs en conteneur, des applications web déployées depuis GitHub et des quiz corrigés automatiquement. Essayez du code sans compte dans le [bac à sable](https://mitsurutech.co.uk/playground).

D'autres labs de la même maison : [lab-jupyter-data](https://github.com/mitsurutech/lab-jupyter-data), [lab-spark](https://github.com/mitsurutech/lab-spark), [lab-kafka](https://github.com/mitsurutech/lab-kafka), [lab-sysdesign-lab](https://github.com/mitsurutech/lab-sysdesign-lab).
