import pygame

class BtnGUI:

    def __init__(self, texte: str, police):
        self.texte = texte
        self.police = police
        self.active = False

        self.surf = pygame.Surface((0, 0))
        self.maj_surf()

    def maj_surf(self):
        """ Met à jour la surface selon l'état du bouton. """
        couleur = "yellow" if self.active else "white" # Totalement pas inspiré d'un certain jeu
        self.surf = self.police.render(self.texte, True, couleur)

    def activer(self):
        """ Active le bouton. """
        self.active = True
        self.maj_surf()
    
    def desactiver(self):
        """ Désactive le bouton. """
        self.active = False
        self.maj_surf()

    def afficher(self, fenetre, centre: tuple[int, int]):
        """ Affiche le bouton à un point donné,
            qui sera le centre. """
        rect = self.surf.get_rect(center=centre)
        fenetre.blit(self.surf, rect)
