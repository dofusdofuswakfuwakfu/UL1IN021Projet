import pygame
import sys
from player import Player
from etats import *
from serveur_web.level import Niveau
from pathlib import Path

ECRAN       = (256, 240) # Il s'agit de 16x15 blocs (un bloc fait 16x16)
FPS         = 30
BASE_DIR    = Path(__file__).resolve().parent

class Jeu:

    def __init__(self):
        pygame.init()

        # Fenêtre
        self.width, self.height = ECRAN
        self.fenetre = pygame.display.set_mode(ECRAN)
        pygame.display.set_caption("Plumber Bros: GOTY")

        # Clock
        self.framerate = pygame.time.Clock()

        # Statut
        self.en_cours = True

        # Niveaux (On part du principe qu'il y en a)
        nivs_dir = Path(BASE_DIR, "serveur_web/niveaux")
        self.noms_nivs = []
        for niv in nivs_dir.iterdir():
            self.noms_nivs.append(niv.name[:-4]) # Supprimer le format

        # Police (On part du principe qu'il y en a, également)
        police_chemin = Path(BASE_DIR, "serveur_web/polices/PrStart.ttf")
        self.police = pygame.font.Font(str(police_chemin), 8)

        # Etat initial
        self.etat = EtatMenu(self)

    def changer_etat(self, nouv_etat):
        """ Change l'état du jeu. """
        self.etat = nouv_etat # Peut-être une pile pour l'historique

    def affiche_txt_centre(self, message: str, y: float):
        """ Affiche un texte au centre, à partir du message et du y donnés. """
        # TODO: Méthode pour afficher un texte non centré, pour score etc
        txt_aff = self.police.render(message, True, "white")
        rect = txt_aff.get_rect(center=(self.width // 2, y))
        self.fenetre.blit(txt_aff, rect)

    def executer(self):
        """ Lance la boucle du jeu. """
        while self.en_cours:
            dt = self.framerate.tick(FPS) / 1000 # conversion pour Player()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.en_cours = False
                    sys.exit()
                else:
                    self.etat.gerer_event(event)

            self.etat.update(dt)
            self.fenetre.fill((25, 25, 25))
            self.etat.afficher(self.fenetre)
            pygame.display.flip()

        pygame.quit()


if __name__ == "__main__":
    jeu = Jeu()
    jeu.executer()
