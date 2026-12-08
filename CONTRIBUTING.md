# Contribuer à todoscan

Merci de votre intérêt ! Toutes les contributions sont les bienvenues : bugs, idées, documentation, code.

## Mise en place

```bash
git clone https://github.com/elnani06/todoscan.git
cd todoscan
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

## Avant de proposer une Pull Request

```bash
ruff check .
pytest
```

1. Forkez le dépôt et créez une branche (`git checkout -b ma-fonctionnalite`).
2. Ajoutez des tests pour tout nouveau comportement.
3. Faites des commits clairs et ouvrez une Pull Request décrivant le changement.

## Idées pour débuter

Cherchez les issues étiquetées `good first issue`, ou lancez `todoscan .` sur ce dépôt. 😉
