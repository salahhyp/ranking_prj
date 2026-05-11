# Projet 7 – Simulation d’un Google Bombing

Ce dossier contient une petite base de code pour étudier une attaque de type « Google bombing » sur Pagerank.

## Fichiers

- `pagerank.py` : chargement d’un graphe depuis un fichier texte (liste d’arcs) et calcul du Pagerank par itération de puissance.
- `attacks.py` : construction de trois types de graphes d’attaquants autour d’une cible.
- `experiments.py` : script principal qui choisit trois cibles (forte, moyenne, faible pertinence), lance les attaques, affiche quelques résultats numériques et trace des courbes.

## Format du graphe

Le graphe du web est lu à partir d’un fichier texte de type « liste d’arcs » :

```text
source target
source target
...
```

Les sommets sont numérotés à partir de 1 dans le fichier (convention classique pour les jeux de données). Chaque ligne non vide contient deux entiers séparés par des espaces. Les lignes commençant par `#` sont ignorées.

Par défaut, le chemin vers ce fichier est `data/graph.txt` dans `experiments.py`. Il suffit de modifier cette chaîne pour utiliser un autre graphe.

## Lancer une expérience

1. Installer les dépendances (dans un environnement Python propre) :

```bash
pip install -r requirements.txt
```

2. Vérifier / adapter le chemin du fichier de graphe dans `experiments.py`.

3. Lancer :

```bash
python experiments.py
```

Le script affiche dans le terminal l’effet des différentes attaques sur les trois cibles, et ouvre des figures avec les gains relatifs en fonction du nombre d’assaillants.

