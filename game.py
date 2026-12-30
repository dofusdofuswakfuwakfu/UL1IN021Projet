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

        # Joueur
        self.j = Player()
        self.j_surf = pygame.Surface((self.DISPLAY_W, self.DISPLAY_H)) # Sera modif par le niveau
        self.d = (0, 0)

    def afficher(self):
        """ Débute la boucle du jeu. """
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
            if self.niv:
                x, y = self.j.pos.x, self.j.pos.y
                self.camera_niv((x, y))
                self.j.move(self.d)
                self.j.update(self.niv)
                self.afficher_joueur()

            pygame.display.update()

    def selectionner_niv(self, nom_fichier: str):
        """ Sélectionne un niveau à partir du nom de son fichier. """
        self.niv = Niveau(nom_fichier)
        
        # Mettre le joueur au spawn
        self.j.pos.x, self.j.pos.y = self.niv.tilemap.spawn
        self.j.pos.x, self.j.pos.y = self.j.pos.x*16, self.j.pos.y*16

        # Modifier la surface du joueur
        x, y = self.niv.tilemap.width, self.niv.tilemap.height
        self.j_surf = pygame.Surface((x*16, y*16))
        self.j_surf.set_colorkey((0,0,0))
    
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
        
        self.fenetre.blit(self.niv.surf, (-x, 0))
        self.fenetre.blit(self.j_surf, (-x, 0))
    
    def afficher_joueur(self):
        """ Affiche le joueur sur sa propre surface. """
        self.j_surf.fill((0, 0, 0))
        x, y = self.j.pos.x, self.j.pos.y
        rect = (x, y, 12, 12)
        pygame.draw.rect(self.j_surf, (255, 255, 255), rect)
    
if __name__ == '__main__':
    jeu = Jeu()
    while jeu.en_cours:
        jeu.en_jeu = True
        jeu.afficher()
