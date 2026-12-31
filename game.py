ECRAN = (256, 240)
FPS = 30

import pygame
import sys
from player import Player
from serveur_web.level import Niveau

class Jeu:

    def __init__(self):
        pygame.init()
        self.framerate = pygame.time.Clock()
        pygame.display.set_caption("Plumber Bros : GOTY Edition")

        # Statuts
        self.en_cours, self.en_jeu = True, False

        # Fenetre
        self.DISPLAY_W, self.DISPLAY_H = ECRAN
        self.fenetre = pygame.display.set_mode(ECRAN)
        self.fond = pygame.Surface((self.DISPLAY_W, self.DISPLAY_H))
        
        # Police
        self.police = 'PrStart.ttf'

        # Niveau
        self.niv = None

        # Déplacement
        self.d = (0, 0)

    def afficher(self):
        """ Débute la boucle du jeu. """
        while self.en_jeu:
            self.framerate.tick(FPS)
            self.actions()
            self.afficher_fond()

            if self.niv:
                self.camera_niv((self.niv.j.pos.x, self.niv.j.pos.y))
                self.niv.j.move(self.d)
                self.niv.j.update(self.niv)

            pygame.display.update()

    def selectionner_niv(self, nom_fichier: str):
        """ Sélectionne un niveau à partir du nom de son fichier. """
        self.niv = Niveau(nom_fichier)
    
    def camera_niv(self, point: tuple[float, float]):
        """ Affiche un niveau à partir d'un certain point,
            ce point étant (presque) le centre de l'image affichée. 
        """
        x, _ = point
        x = x - 7.5*16 # Décalage à choisir 
        lim_d = max(self.niv.tilemap.width*16 - 16*16, 0)

        # Limite gauche
        if x <= 0:
            x = 0
        # Limite droite
        elif x > lim_d:
            x = lim_d
        
        self.fenetre.blit(self.niv.tilemap.surf, (-x, 0))
        self.fenetre.blit(self.niv.j.surf, (-x, 0))
    
    def actions(self):
        """ Prend en compte les inputs de l'utilisateur. """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.en_cours, self.en_jeu = False, False
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_t:
                    self.selectionner_niv('tutoriel')
                elif event.key == pygame.K_SPACE:
                    self.niv.j.jump()
                elif event.key == pygame.K_RIGHT:
                    self.d = (+80, 0)
                elif event.key == pygame.K_LEFT:
                    self.d = (-80, 0)
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    self.d = (0, 0)
                elif event.key == pygame.K_LEFT:
                    self.d = (0, 0)
    
    def afficher_fond(self):
        """ Affiche le fond du jeu. """
        self.fond.fill('gray')
        self.fenetre.blit(self.fond, (0, 0))

    
if __name__ == '__main__':
    jeu = Jeu()
    while jeu.en_cours:
        jeu.en_jeu = True
        jeu.afficher()
