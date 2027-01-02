import sqlite3
import csv
from maths import * # does this werk
from pathlib import Path
from player import *
import pygame

BASE_DIR    = Path(__file__).resolve().parent
TAILLE_BLOC = 16
NB_BLOCS    = 7

class Tile:

    def __init__(self, nb, img = None, proprietes={
        'collisions': True,
        'obstacle': False,
        'victoire': False}):
        self.id = nb
        self.img = img
        self.proprietes = proprietes

    def afficher(self, pos: tuple[int, int], surface: pygame.Surface):
        """ Affiche le tile sur une surface.
            Ne fait rien si le bloc est -1, ou si l'image n'est pas fournie.
        """
        if self.id == -1 or self.img == None:
            return
        x, y = pos
        surface.blit(self.img, (x*TAILLE_BLOC, y*TAILLE_BLOC))

class Tilemap:

    def __init__(self, nom_fichier: str = None, height: int = 16):
        self.value = []
        self.height = height
        self.imgs_blocs = []
        self.init_imgs_blocs()

        if nom_fichier:
            self.maj_tilemap(nom_fichier)
            self.spawn = self.chercher_debut()
        else:
            for y in range(height):
                self.value.append([])
        self.width = len(self.value[0])

        self.surf = pygame.Surface((self.width*16, self.height*16))
        self.surf.fill((0, 0, 0))
        self.surf.set_colorkey((0, 0, 0))
        self.afficher()

    def maj_tilemap(self, nom_fichier: str):
        """ Met à jour la valeur du tilemap à partir du nom
            d'un fichier. 
        """
        # Le tableau d'IDs
        with open(str(Path(BASE_DIR, f'niveaux/{nom_fichier}.csv'))) as data:
            data = csv.reader(data, delimiter=',')
            for row in data:
                self.value.append(list(row))

        # Conversion en Tile
        for y, _ in enumerate(self.value):
            for x, _ in enumerate(self.value[0]):
                nb = int(self.value[y][x])
                params = {'collisions': True, 'obstacle': False, 'victoire': False}
                if nb in [i for i in range(6)]:
                    params['collisions'] = False
                if nb in [1, 2]:
                    params['victoire'] = True
                elif nb in [3, 4, 5]:
                    params['obstacle'] = True
                self.value[y][x] = Tile(nb, self.imgs_blocs[nb], params)

    def init_imgs_blocs(self):
        """ Charge les images des blocs. """
        for i in range(NB_BLOCS):
            path = Path(BASE_DIR, f'static/images/blocs/bloc_{i}.png')
            self.imgs_blocs.append(pygame.image.load(str(path)))

    def afficher(self):
        """ Affiche le tilemap sur sa surface. """
        self.surf.fill((0, 0, 0))
        for y, _ in enumerate(self.value):
            for x, _ in enumerate(self.value[0]):
                self.value[y][x].afficher((x, y), self.surf)

    def etendre(self, colonnes: int):
        """ Ajoute n colonnes au niveau """
        assert colonnes >= 0
        self.width += colonnes
        for _ in range(colonnes):
            for y in range(self.height):
                self.value[y].append(Tile(-1))
        self.surf = pygame.Surface((self.width*16, self.height*16))
        self.afficher()

    def chercher_debut(self) -> tuple[int, int]:
        """ Retourne la position spawn du joueur """
        for y, _ in enumerate(self.value):
            for x, _ in enumerate(self.value[0]):
                if self.value[y][x].id == 0:
                    return (x, y)

class Niveau:
    """ """
    def __init__(self, nom_fichier: str = None):
        self.tilemap = Tilemap(nom_fichier)
        self.j = Player()
        self.j.initialise_niv(self)

    def collision(self, x, y, width, height) -> bool:
        """ Vérifie collisions entre un point
            et les blocs autour de lui.
        """

        gauche = int(x // 16)
        droite = int((x + width - 0.001) // 16)
        haut = int(y // 16)
        bas = int((y + height - 0.001) // 16)

        for y in range(haut, bas + 1):
            for x in range(gauche, droite + 1):
                if x < 0 or x >= self.tilemap.width:
                    continue
                if y < 0 or y >= self.tilemap.height:
                    continue

                tile = self.tilemap.value[y][x]

                if tile.id != -1 and tile.proprietes['collisions']:
                    return True

        return False

    def obtenir_progression(self) -> float:
        """ Obtient la progression du joueur,
            qui se situe entre 0 et 100.
        """
        return round(self.j.pos.x / (self.tilemap.width*16) * 100, 1)

class NiveauBD:
# J'aurais pu faire une classe base de données et puis en hériter
# Mais pour seulement deux tables je pense qu'il n'y en a pas besoin

    def __init__(self, database) -> None:
        self.con = sqlite3.connect(Path(BASE_DIR, database), check_same_thread=False)
        self.cur = self.con.cursor()

        self.cur.execute("""CREATE TABLE IF NOT EXISTS Niveaux(
            niv_id          INTEGER PRIMARY KEY AUTOINCREMENT,
            niv_nom         VARCHAR(20) UNIQUE,
            niv_createur    VARCHAR(20),
            FOREIGN KEY     (niv_createur) REFERENCES Compte(cpt_pseudo)
        );""")
        self.POINTS_CREATION = 50 # À définir
        self.initialiser()

        self.con.execute("PRAGMA foreign_keys = ON")

    def __str__(self) -> list:
        """ Affiche l'ensemble des niveaux crées sur le site. """
        res = self.cur.execute("SELECT * FROM Niveaux")
        return str(res.fetchall())

    def creer(self, nom: str, createur: str) -> bool:
        """ Crée un niveau et donne des points à son créateur.
            Retourne False si le créateur n'existe pas ou si
            le nom du niveau est déjà utilisé.
        """
        createur = createur.lower().strip()

        # Existence du créateur
        res = self.cur.execute("""SELECT * FROM Compte
                                WHERE cpt_pseudo = :pseudo
                                """, {'pseudo': createur})
        if res.fetchall() == []:
            return False

        # Unicité du nom
        res = self.cur.execute("""SELECT * FROM Niveaux 
                                WHERE niv_nom = :nom 
                                """, {'nom': nom})
        if res.fetchone() != None:
            return False

        try:
            # Création du niveau
            self.cur.execute("""
                INSERT INTO Niveaux (niv_nom, niv_createur)
                VALUES (:nom, :createur)
            """, {
                'nom': nom,
                'createur': createur
            })

            # Attribution des points
            self.cur.execute("""
                UPDATE Compte
                SET cpt_score_c = cpt_score_c + :points
                WHERE cpt_pseudo = :pseudo
            """, {
                'points': self.POINTS_CREATION,
                'pseudo': createur
            })

            self.con.commit()
            return True

        except:
            self.con.rollback()
            return False

    # XXX: Supprimer un niveau ne retire pas les points
    def supprimer(self, nom: str) -> None:
        """ Supprime un niveau depuis son nom. """
        params = {'nom' : nom}
        res = self.cur.execute("DELETE FROM Niveaux WHERE niv_nom = :nom", params)
        self.con.commit()

    def initialiser(self) -> None:
        """ Initialise les niveaux de base. """
        for i in range(1, 4):
            nom = f'niveau_{i}'
            self.cur.execute("""INSERT OR IGNORE INTO Niveaux (niv_nom, niv_createur) 
                            VALUES (:nom, 'inconnu')
                            """, {'nom': nom})
        self.con.commit()

    def lister(self) -> list:
        """ Retourne tous les niveaux et leurs créateurs. """
        res = self.cur.execute("""SELECT niv_nom, niv_createur 
                                FROM Niveaux 
                                ORDER BY niv_id""")
        return res
