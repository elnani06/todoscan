# todoscan

[![CI](https://github.com/elnani06/todoscan/actions/workflows/ci.yml/badge.svg)](https://github.com/elnani06/todoscan/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Un petit outil en ligne de commande qui scanne votre projet et liste les commentaires
`TODO`, `FIXME`, `HACK`, `XXX` et `BUG`.

## Installation

```bash
pip install todoscan        # une fois publié sur PyPI
# ou, depuis les sources :
pip install -e .
```

## Utilisation

```bash
todoscan                          # scanne le dossier courant
todoscan src/ -t TODO,FIXME       # choisir les tags
todoscan . -e docs -e examples    # ignorer des dossiers
todoscan . -f json                # sortie JSON
todoscan . --fail-on-found        # code de sortie 1 s'il reste des éléments (CI)
```

Exemple de sortie :

```
src/app.py:12: [TODO] gérer le cas où le fichier est vide
src/utils.py:40: [FIXME] fuite mémoire

2 élément(s) trouvé(s) (1 FIXME, 1 TODO)
```

## Développement

Voir [CONTRIBUTING.md](CONTRIBUTING.md).

## Idées de contributions

- Support d'un fichier `.todoscanignore`
- Sortie Markdown / SARIF
- Coloration de la sortie terminal
- Filtrage par auteur (`TODO(alice)`)

## Licence

[MIT](LICENSE)
