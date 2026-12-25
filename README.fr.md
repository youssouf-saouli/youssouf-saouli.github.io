# Youssouf SAOULI, portfolio

**[Ouvrir le site](https://youssouf-saouli.github.io/fr/)** · [English](README.md)

Une page qui présente mes projets. Chaque bande prend les couleurs du projet qu'elle montre, et le panneau de gauche suit. En français et en anglais.

![La page d'accueil](docs/home-fr.png)

## Fonctionnement
HTML, CSS et 15 lignes de JavaScript, sans framework. Un script Python écrit les deux langues à partir d'une seule liste : un projet n'est décrit qu'à un endroit.

| Dossier | Contenu |
|---|---|
| `scripts/projects.py` | Tous les textes, couleurs et liens |
| `scripts/build.py` | Écrit les deux pages, le plan du site et `llms.txt` |
| `site/` | Ce qui est mis en ligne |

## Le modifier
1. Modifiez `scripts/projects.py`.
2. Lancez `python scripts/build.py` (Python 3, rien à installer).
3. Regardez le résultat : `python -m http.server -d site`, puis ouvrez http://localhost:8000

Chaque envoi sur `main` publie le site avec GitHub Actions.

## Licence
Code : [MIT](LICENSE). Police : Schibsted Grotesk, [SIL Open Font License](site/fonts/OFL.txt).
