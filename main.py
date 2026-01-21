"""
ISOLA - Jeu de Stratégie
Un jeu de plateau où deux joueurs s'affrontent en se déplaçant et en détruisant des cases.
Le premier joueur qui ne peut plus bouger perd la partie.
"""

import pygame
import sys
from src.game import Game
from src.config import CONFIG

def main():
    """Point d'entrée principal du jeu"""
    pygame.init()
    pygame.mixer.init()
    
    # Créer l'écran en plein écran
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    pygame.display.set_caption("ISOLA - Jeu de Stratégie")
    
    # Créer l'horloge pour la gestion du FPS
    clock = pygame.time.Clock()
    
    # Créer & lancer le jeu
    game = Game(screen, clock)
    game.run()
    
    # Quitter
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
