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
        self.display = pygame.Surface((self.DISPLAY_W, self.DISPLAY_H))
        
        # Police
        self.police = 'PrStart.ttf'

        # Niveau
        self.niv = None
        self.niv_surface = None

        # Joueur
        self.j = Player()
        self.d = (0, 0)

    def afficher(self):
        while self.en_jeu:
            self.framerate.tick(FPS)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.en_cours, self.en_jeu = False, False
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_t:
                        self.selectionner_niv('tutoriel')
                    elif event.key == pygame.K_SPACE:
                        self.j.jump()
                    elif event.key == pygame.K_RIGHT:
                        self.d = (+80, 0)
                    elif event.key == pygame.K_LEFT:
                        self.d = (-80, 0)
                elif event.type == pygame.KEYUP:
                    if event.key == pygame.K_RIGHT:
                        self.d = (0, 0)
                    elif event.key == pygame.K_LEFT:
                        self.d = (0, 0)
            
            self.display.fill('gray')
            self.fenetre.blit(self.display, (0, 0))
            if self.niv_surface:
                self.fenetre.blit(self.niv_surface, (0, 0))
                x, y = self.j.pos.x, self.j.pos.y
                rect = (x, y, 12, 12)
                self.j.move(self.d)
                self.j.update(self.niv)
                pygame.draw.rect(self.fenetre, (255, 255, 255), rect)

            pygame.display.update()

    def selectionner_niv(self, nom_fichier):
        self.niv = Niveau(nom_fichier)
        taille_niv = (self.niv.tilemap.width*16, self.niv.tilemap.height*16)
        self.niv_surface = pygame.Surface((self.DISPLAY_W, self.DISPLAY_H))
        self.niv_surface.set_colorkey((0,0,0))
        self.niv.tilemap.afficher(self.niv_surface)
        
        self.j.pos.x, self.j.pos.y = self.niv.tilemap.spawn
        self.j.pos.x, self.j.pos.y = self.j.pos.x*16, self.j.pos.y*16

if __name__ == '__main__':
    jeu = Jeu()
    while jeu.en_cours:
        jeu.en_jeu = True
        jeu.afficher()
