import pygame
from player import Player
from serveur_web.level import Niveau
from pathlib import Path

class Etat:

    def __init__(self, jeu):
        self.jeu = jeu

    def gerer_event(self, event):
        """ Prend en compte les inputs de l'utilisateur.  """
        pass

    def update(self, dt):
        """ Met à jour l'état. """
        pass

    def afficher(self, fenetre):
        """ Affiche l'état sur une fenêtre donnée. """
        pass

class EtatMenu(Etat):

    def gerer_event(self, event):
        """ Prend en compte les inputs de l'utilisateur. """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.jeu.changer_etat(EtatSelecteurNiv(self.jeu))
            elif event.key == pygame.K_ESCAPE:
                self.jeu.en_cours = False

    def afficher(self, fenetre):
        """ Affiche le menu sur une fenêtre donnée. """
        self.jeu.affiche_txt_centre("PLUMBER BROS", 65)
        self.jeu.affiche_txt_centre("> APPUYEZ SUR LE BOUTON <", 125)

class EtatSelecteurNiv(Etat):

    def __init__(self, jeu):
        self.jeu = jeu
        self.nivs = jeu.noms_nivs
        self.indice = 0

    def gerer_event(self, event):
        """ Prend en compte les inputs de l'utilisateur. """
        if event.type != pygame.KEYDOWN:
            return

        nb_nivs = len(self.nivs)
        if event.key == pygame.K_ESCAPE:
            self.jeu.changer_etat(EtatMenu(self.jeu))
        elif event.key == pygame.K_LEFT and self.nivs:
            self.indice = (self.indice - 1) % nb_nivs
        elif event.key == pygame.K_RIGHT and self.nivs:
            self.indice = (self.indice + 1) % nb_nivs
        elif event.key == pygame.K_SPACE and self.nivs:
            self.jeu.changer_etat(EtatJeu(self.jeu, self.nivs[self.indice]))

    def afficher(self, fenetre):
        """ Affiche le sélecteur de niveaux sur une fenêtre donnée. """
        self.jeu.affiche_txt_centre("SELECTIONNER VOTRE NIVEAU", 50)
        self.jeu.affiche_txt_centre("AVEC LE JOYSTICK", 75)

        if self.nivs:
            self.jeu.affiche_txt_centre("<", 120)
            self.jeu.affiche_txt_centre(self.nivs[self.indice], 135)
            self.jeu.affiche_txt_centre(">", 150)
            self.jeu.affiche_txt_centre("BOUTON -> COMMENCER", 180)
        else:
            self.jeu.affiche_txt_centre("AUCUN NIVEAU TROUVÉ", 135)

        self.jeu.affiche_txt_centre("echap pour retourner (temp)", 200)

class EtatJeu(Etat):

    def __init__(self, jeu, nom_niv: str):
        self.jeu = jeu
        self.nom_niv = nom_niv
        self.niv = Niveau(nom_niv)
        self.ori = 0 # 1 à droite -1 à gauche
        # Orientation pour ne pas mélanger avec dir
        # TODO: Score (Si le temps le permet)

    def gerer_event(self, event):
        """ Prend en compte les inputs de l'utilisateur. """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                self.ori = 1
            elif event.key == pygame.K_LEFT:
                self.ori = -1
            elif event.key == pygame.K_SPACE:
                self.niv.j.jump()
            elif event.key == pygame.K_ESCAPE:
                self.jeu.changer_etat(EtatMenu(self.jeu))

            elif event.key == pygame.K_p:
                print(self.niv.obtenir_progression())

        elif event.type == pygame.KEYUP:
            if event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_LEFT]:
                    self.ori = -1
                elif keys[pygame.K_RIGHT]:
                    self.ori = 1
                else:
                    self.ori = 0

    def update(self, dt):
        """ Met à jour la position du joueur, et
            vérifie perte ou victoire.
        """
        self.niv.j.move((self.ori * 80, 0))
        self.niv.j.update(self.niv, dt)

        self.verif_defaite()

        if isinstance(self.jeu.etat, EtatDefaite):
            return

        self.verif_victoire()

    def afficher(self, fenetre):
        """ Affiche le jeu sur une fenêtre donnée. """
        x = self.niv.j.pos.x - 7.5 * 16 # Milieu à définir (normalement c'est bon !)
        lim_d = max(self.niv.tilemap.width * 16 - 16*16, 0)

        # Limite gauche
        x = max(x, 0)
        # Limite droite
        x = min(x, lim_d)

        fenetre.blit(self.niv.tilemap.surf, (-int(x), 0))
        fenetre.blit(self.niv.j.surf, (-int(x), 0))

    def verif_defaite(self):
        """ Vérifier la défaite du joueur,
            selon la même logique que défaite.
        """
        j = self.niv.j
        tilemap = self.niv.tilemap

        # Même logique que Niveau().collision()
        gauche = int(j.pos.x // 16)
        droite = int((j.pos.x + j.width - 0.001) // 16)
        haut = int(j.pos.y // 16)
        bas = int((j.pos.y + j.height - 0.001) // 16)

        for y in range(haut, bas + 1):
            for x in range(gauche, droite + 1):
                if x < 0 or x >= tilemap.width:
                    continue
                if y < 0 or y >= tilemap.height:
                    continue
                tile = tilemap.value[y][x]
                if tile.proprietes['obstacle']:
                    self.jeu.changer_etat(EtatDefaite(self.jeu, self.nom_niv))
                    return

    def verif_victoire(self):
        """ Vérifier la victoire du joueur,
            selon la même logique que défaite.
        """
        j = self.niv.j
        tilemap = self.niv.tilemap

        # Même logique que Niveau().collision()
        gauche = int(j.pos.x // 16)
        droite = int((j.pos.x + j.width - 0.001) // 16)
        haut = int(j.pos.y // 16)
        bas = int((j.pos.y + j.height - 0.001) // 16)

        for y in range(haut, bas + 1):
            for x in range(gauche, droite + 1):
                if x < 0 or x >= tilemap.width:
                    continue
                if y < 0 or y >= tilemap.height:
                    continue
                tile = tilemap.value[y][x]

                if tile.proprietes['victoire']:
                    self.jeu.changer_etat(EtatVictoire(self.jeu))
                    return

class EtatDefaite(Etat):

    def __init__(self, jeu, nom_niv):
        self.jeu = jeu
        self.nom_niv = nom_niv

    def gerer_event(self, event):
        """ Vérifie les inputs de l'utilisateur. """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.jeu.changer_etat(EtatJeu(self.jeu, self.nom_niv))
            elif event.key == pygame.K_ESCAPE:
                self.jeu.changer_etat(EtatMenu(self.jeu))

    def afficher(self, fenetre):
        """ Affiche la défaite sur une fenêtre donnée. """
        self.jeu.affiche_txt_centre("DEFAITE", 50)
        self.jeu.affiche_txt_centre("BOUTON : REESSAYER", 80)
        self.jeu.affiche_txt_centre("echap pour aller au menu (temp)", 110)

class EtatVictoire(Etat):

    def __init__(self, jeu):
        self.jeu = jeu

    def gerer_event(self, event):
        """ Vérifie les inputs de l'utilisateur. """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.jeu.changer_etat(EtatMenu(self.jeu))

    def afficher(self, fenetre):
        """ Affiche la victoire sur une fenêtre donnée. """
        self.jeu.affiche_txt_centre("VICTOIRE!", 50)
        self.jeu.affiche_txt_centre("BOUTON : Retourner au menu", 95)
