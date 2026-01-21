# ISOLA - Jeu de Stratégie

Un jeu de plateau stratégique pour deux joueurs développé en Python avec Pygame.

## Description

ISOLA est un jeu de stratégie abstrait où deux joueurs s'affrontent sur un plateau de 7x7 cases. À chaque tour, un joueur déplace son pion sur une case adjacente, puis détruit une case du plateau. Le premier joueur qui ne peut plus se déplacer perd la partie.

## Règles du jeu

1. **Placement initial** : Chaque joueur place son pion sur une case libre du plateau
2. **Tour de jeu** : À son tour, un joueur doit :
   - Déplacer son pion sur une case adjacente libre (8 directions possibles)
   - Détruire une case vide du plateau
3. **Victoire** : Le joueur qui ne peut plus se déplacer perd la partie

## Installation

### Prérequis

- Python 3.7 ou supérieur
- Pygame

### Installation des dépendances

```bash
pip install -r requirements.txt
```

## Lancement du jeu

```bash
python main.py
```

Le jeu se lance en plein écran. Utilisez `ESC` pour quitter à tout moment.

## Fonctionnalités

- Interface graphique élégante et moderne
- Configuration des joueurs (noms et couleurs personnalisés)
- Palette de 7 couleurs au choix
- Indicateurs visuels pour les mouvements et actions possibles
- Détection automatique de la victoire
- Console de débogage intégrée (activable dans la config)
- Écran de victoire avec option de rejouer

## Contrôles

- **Souris** : Navigation dans les menus et actions de jeu
- **Clavier** : Saisie des pseudos dans l'écran de configuration
- **R** : Recommencer une partie (après victoire)
- **ESC** : Quitter le jeu

## Structure du projet

```
isola_game/
│
├── main.py                 # Point d'entrée du jeu
├── requirements.txt        # Dépendances Python
├── README.md              # Documentation
│
└── src/                   # Code source
    ├── __init__.py
    ├── config.py          # Configuration globale
    ├── game.py            # Classe principale du jeu
    ├── board.py           # Gestion du plateau
    ├── player.py          # Gestion des joueurs
    ├── utils.py           # Fonctions utilitaires
    │
    └── screens/           # Écrans du jeu
        ├── __init__.py
        ├── loading_screen.py    # Écran de chargement
        ├── title_screen.py      # Écran titre
        ├── setup_screen.py      # Configuration des joueurs
        └── game_screen.py       # Écran de jeu principal
```

## Configuration

Vous pouvez modifier les paramètres du jeu dans `src/config.py` :

- `DEBUG` : Active/désactive le mode débogage
- `IN_GAME_CONSOLE` : Affiche/masque la console en jeu
- `BOARD_SIZE` : Taille du plateau (par défaut 7x7)
- `MAX_NAME_LENGTH` : Longueur maximale des pseudos
- `FPS` : Images par seconde

## Personnalisation

### Ajouter des couleurs

Modifiez `COLOR_PALETTE` dans `src/config.py` :

```python
COLOR_PALETTE = [
    ("Nom", (R, G, B)),
    # Ajoutez vos couleurs ici
]
```

### Changer le thème

Modifiez `THEME_COLORS` dans `src/config.py` pour personnaliser les couleurs de l'interface.

## Débogage

Pour activer le mode débogage :

1. Ouvrez `src/config.py`
2. Définissez `DEBUG = True`
3. Définissez `IN_GAME_CONSOLE = True` pour voir les logs en jeu

## Licence

Ce projet est un jeu éducatif développé pour l'apprentissage de Python et Pygame.

## Auteurs

Développé avec PyGame par Kevin & Anwar

## Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer de nouvelles fonctionnalités
- Améliorer la documentation
- Pull requests

## Contact

Pour toute question ou suggestion, n'hésitez pas à ouvrir une issue sur le projet.

---

Bon jeu !