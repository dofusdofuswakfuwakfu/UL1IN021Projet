import pygame
import sys
from player import Player
from etats import *
from serveur_web.comptes import Comptes
from serveur_web.level import Niveau, NiveauBD
from pathlib import Path

ECRAN       = (256, 240) # Il s'agit de 16x15 blocs (un bloc fait 16x16)
FPS         = 30
BASE_DIR    = Path(__file__).resolve().parent

class Jeu:

    def __init__(self):
        pygame.init()

        # Fenêtre
        self.width, self.height = ECRAN
        self.ecran = pygame.Surface(ECRAN) # Écran = 256x240 sans upscale
        self.fenetre = pygame.display.set_mode(ECRAN)
        pygame.display.set_caption("Plumber Bros: GOTY")

        # Clock
        self.framerate = pygame.time.Clock()

        # Statut
        self.en_cours = True
        self.plein_ecran = False

        # Niveaux (On part du principe qu'il y en a)
        self.init_nivs()

        # Police (On part du principe qu'il y en a, également)
        police_chemin = Path(BASE_DIR, "serveur_web/polices/PrStart.ttf")
        self.police = pygame.font.Font(str(police_chemin), 8)

        # Etat initial
        self.etat = EtatMenu(self)

    def changer_etat(self, nouv_etat):
        """ Change l'état du jeu. """
        self.etat = nouv_etat # Peut-être une pile pour l'historique

    def affiche_txt_centre(self, message: str, y: float, surligne = False):
        """ Affiche un texte au centre, à partir du message et du y donnés. """
        # TODO: Méthode pour afficher un texte non centré, pour score etc
        txt_aff = self.police.render(message, True, "yellow" if surligne else "white")
        rect = txt_aff.get_rect(center=(self.width // 2, y))
        self.ecran.blit(txt_aff, rect)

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
            self.ecran.fill((25, 25, 25))
            self.etat.afficher(self.ecran)
            self.afficher_ecran()
            pygame.display.flip()

        pygame.quit()

    def basculer_plein_ecran(self):
        """ Active ou désactive le plein écran. """
        self.plein_ecran = not self.plein_ecran

        if self.plein_ecran:
            self.fenetre = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        else:
            self.fenetre = pygame.display.set_mode(ECRAN)
    
    def afficher_ecran(self):
        """ Affiche le jeu à la bonne échelle. """
        largeur, hauteur = self.fenetre.get_size()

        echelle = min(largeur // self.width, hauteur // self.height)
        echelle = max(echelle, 1)

        taille = (self.width * echelle, self.height * echelle)
        image = pygame.transform.scale(self.ecran, taille)

        x = (largeur - taille[0]) // 2
        y = (hauteur - taille[1]) // 2

        self.fenetre.fill((0, 0, 0))
        self.fenetre.blit(image, (x, y))

    def init_nivs(self):
        """ Initialise les niveaux. """
        cpt = Comptes('comptes.db')
        niv = NiveauBD('comptes.db')
        niv.initialiser()

        donnees = niv.lister()

        self.noms_nivs = []
        self.createurs_nivs = {}

        for nom, createur in donnees:
            chemin = Path(BASE_DIR, "serveur_web/niveaux", f"{nom}.csv")

            if chemin.exists():
                self.noms_nivs.append(nom)
                self.createurs_nivs[nom] = createur

if __name__ == "__main__":
    jeu = Jeu()
    jeu.executer()
