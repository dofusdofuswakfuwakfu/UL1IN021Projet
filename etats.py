import pygame
from player import Player
from serveur_web.level import Niveau
from pathlib import Path
from interface import BtnGUI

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

    def __init__(self, jeu):
        self.jeu = jeu

        self.boutons = [
            BtnGUI("JOUER", jeu.police),
            BtnGUI("PLEIN ECRAN", jeu.police),
            BtnGUI("QUITTER", jeu.police)
        ]
        self.nb_btn = len(self.boutons)

        self.indice_btn = 0
        self.boutons[self.indice_btn].activer()

    def gerer_event(self, event):
        """ Prend en compte les inputs de l'utilisateur. """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if self.indice_btn == 0: # Commencer
                    self.jeu.changer_etat(EtatSelecteurNiv(self.jeu))
                elif self.indice_btn == 1: # Fullscreen
                    self.jeu.basculer_plein_ecran()
                elif self.indice_btn == 2: # Sortir
                    self.jeu.en_cours = False

            elif event.key == pygame.K_DOWN:
                self.boutons[self.indice_btn].desactiver()
                self.indice_btn = (self.indice_btn + 1) % self.nb_btn
                self.boutons[self.indice_btn].activer()

            elif event.key == pygame.K_UP:
                self.boutons[self.indice_btn].desactiver()
                self.indice_btn = (self.indice_btn - 1) % self.nb_btn
                self.boutons[self.indice_btn].activer()

    def afficher(self, fenetre):
        """ Affiche le menu sur une fenêtre donnée. """
        self.jeu.affiche_txt_centre("PLUMBER BROS", 65)
        for i, bouton in enumerate(self.boutons):
            bouton.afficher(fenetre, (128, 110 + i * 35))

class EtatSelecteurNiv(Etat):

    def __init__(self, jeu):
        self.jeu = jeu
        self.nivs = jeu.noms_nivs
        self.indice = 0

        self.boutons = [
            BtnGUI("COMMENCER", jeu.police),
            BtnGUI("MENU", jeu.police)
        ]
        self.nb_btn = len(self.boutons)

        self.indice_btn = 0
        self.boutons[self.indice_btn].activer()

    def gerer_event(self, event):
        """ Prend en compte les inputs de l'utilisateur. """
        if event.type != pygame.KEYDOWN:
            return

        nb_nivs = len(self.nivs)

        if self.indice_btn == 0: # Selecteur
            if event.key == pygame.K_SPACE:
                self.jeu.changer_etat(EtatJeu(self.jeu, self.nivs[self.indice]))
            if nb_nivs > 0:
                if event.key == pygame.K_LEFT:
                    self.indice = (self.indice - 1) % nb_nivs
                elif event.key == pygame.K_RIGHT:
                    self.indice = (self.indice + 1) % nb_nivs
        elif self.indice_btn == 1: # Revenir au menu
            if event.key == pygame.K_SPACE:
                self.jeu.changer_etat(EtatMenu(self.jeu))

        if event.key == pygame.K_DOWN:
            self.boutons[self.indice_btn].desactiver()
            self.indice_btn = (self.indice_btn + 1) % self.nb_btn
            self.boutons[self.indice_btn].activer()

        if event.key == pygame.K_UP:
            self.boutons[self.indice_btn].desactiver()
            self.indice_btn = (self.indice_btn - 1) % self.nb_btn
            self.boutons[self.indice_btn].activer()

    def afficher(self, fenetre):
        """ Affiche le sélecteur de niveaux sur une fenêtre donnée. """
        self.jeu.affiche_txt_centre("SELECTIONNER VOTRE NIVEAU", 50)

        if self.nivs:
            self.jeu.affiche_txt_centre("<", 75)
            self.jeu.affiche_txt_centre(
                self.nivs[self.indice],
                90,
                True if (self.indice_btn == 0) else False
            )
            createur = self.jeu.createurs_nivs[self.nivs[self.indice]]
            self.jeu.affiche_txt_centre(
                f"PAR {createur.upper()}",
                105,
                True if (self.indice_btn == 0) else False
            )
            self.jeu.affiche_txt_centre(">", 120)
            self.boutons[0].afficher(fenetre, (128, 135)) # Commencer
        else:
            self.jeu.affiche_txt_centre("AUCUN NIVEAU TROUVÉ", 90)

        self.boutons[1].afficher(fenetre, (128, 150)) # Revenir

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
                    # TODO: BUZZER BEEEEEEEEEEP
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
                    # TODO: Peut-être un BEEP ici, d'un autre ton
                    return

class EtatDefaite(Etat):

    def __init__(self, jeu, nom_niv):
        self.jeu = jeu
        self.nom_niv = nom_niv

        self.boutons = [
            BtnGUI("RECOMMENCER", jeu.police),
            BtnGUI("REVENIR AUX NIVEAUX", jeu.police)
        ]
        self.nb_btn = len(self.boutons)

        self.indice_btn = 0
        self.boutons[self.indice_btn].activer()

    def gerer_event(self, event):
        """ Vérifie les inputs de l'utilisateur. """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if self.indice_btn == 0: # Recommencer
                    self.jeu.changer_etat(EtatJeu(self.jeu, self.nom_niv))
                elif self.indice_btn == 1: # Revenir au sélecteur de niveaux
                    self.jeu.changer_etat(EtatSelecteurNiv(self.jeu))

            elif event.key == pygame.K_DOWN:
                self.boutons[self.indice_btn].desactiver()
                self.indice_btn = (self.indice_btn + 1) % self.nb_btn
                self.boutons[self.indice_btn].activer()

            elif event.key == pygame.K_UP:
                self.boutons[self.indice_btn].desactiver()
                self.indice_btn = (self.indice_btn - 1) % self.nb_btn
                self.boutons[self.indice_btn].activer()

    def afficher(self, fenetre):
        """ Affiche la défaite sur une fenêtre donnée. """
        self.jeu.affiche_txt_centre("DEFAITE :(", 50)
        for i, bouton in enumerate(self.boutons):
            bouton.afficher(fenetre, (128, 85 + i*35))

class EtatVictoire(Etat):

    def __init__(self, jeu):
        self.jeu = jeu

    def gerer_event(self, event):
        """ Vérifie les inputs de l'utilisateur. """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.jeu.changer_etat(EtatSelecteurNiv(self.jeu))

    def afficher(self, fenetre):
        """ Affiche la victoire sur une fenêtre donnée. """
        self.jeu.affiche_txt_centre("VICTOIRE!", 50)
        self.jeu.affiche_txt_centre("RETOURNER AU MENU", 95, True)
