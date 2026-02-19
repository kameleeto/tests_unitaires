# tests_unitaires

Exemples de tests unitaires en Python avec **pytest**.

## Structure du projet

```
tests_unitaires/
├── code1.py                  # Fonction total() : somme des éléments d'une liste
├── code1_test.py             # Tests de la fonction total()
├── wallet.py                 # Classe Wallet avec gestion de solde
├── wallet_test.py            # Tests de Wallet (sans fixtures)
├── wallet_fixture_test.py    # Tests de Wallet (avec fixtures et parametrize)
└── requirements.txt
```

## Modules testés

### `code1.py` — `total(liste)`
Renvoie la somme des éléments d'une liste.

### `wallet.py` — `Wallet`
Classe représentant un portefeuille avec :
- `add_cash(amount)` — ajoute de l'argent
- `spend_cash(amount)` — retire de l'argent (lève `InsufficientAmount` si solde insuffisant)

## Concepts abordés

- Assertions simples avec `assert`
- Vérification d'exceptions avec `pytest.raises`
- Fixtures `@pytest.fixture`
- Tests paramétrés `@pytest.mark.parametrize`

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Lancer les tests

```bash
pytest
```
