from maths import *
import pygame

# Paramètres de la gravité / saut (à trouver)
FORCE_GRAVITY           = +560.5
FORCE_JUMP              = -250.0
TERMINAL_VELOCITY       = 200
class Player:
    def __init__(self):
        self.pos = Vector(0, 0)
        self.dir = Vector(0, 0)
        self.acc = Vector(0, FORCE_GRAVITY)
        self.in_air = False

        self.surf = pygame.Surface((0, 0))
        self.surf.fill((0, 0, 0))
        self.surf.set_colorkey((0, 0, 0))

        self.width, self.height = (12, 12) # Sa hitbox

    def jump(self):
        """ Prépare un saut en changant l'accélération"""
        if self.in_air:
            return
        self.dir.y = FORCE_JUMP
        self.pos += self.dir * (1/60)
        self.in_air = True

    def move(self, joystick: tuple[float,float]):
        """ Applique un changement du joystick au joueur """
        self.dir.x = joystick[0]

    def death(self, spawn: tuple[float, float]):
        """ Lors de la mort, ramène le joueur au spawn point """
        self.pos = spawn
        self.dir = Vector(0, 0)

    def update(self, level, dt = 1 / 30):
        """ Calcule la position du joueur après {dt} secondes """
        self.dir += self.acc * dt
        if self.dir.y > TERMINAL_VELOCITY:
            self.dir.y = TERMINAL_VELOCITY
            self.in_air = False # TODO: collisions quand on aura un niveau

        npos = self.pos + self.dir * dt
        self.pos.x = npos.x
        if not level.collision(npos):
            self.pos = npos

        self.afficher()
        return self.pos

    def spawn(self, level):
        """ Met le joueur au début du niveau. """
        x, y = level.tilemap.spawn
        self.pos.x, self.pos.y = x*16, y*16
        self.dir = Vector(0, 0)

    def initialise_niv(self, level):
        """ Initialise le joueur dans un niveau. """
        self.spawn(level)
        self.maj_taille_surf(level)

    def afficher(self):
        """ Affiche le joueur sur sa surface. """
        self.surf.fill((0, 0, 0))
        rect = (self.pos.x, self.pos.y, self.width, self.height) # A modifier par le vrai sprite
        pygame.draw.rect(self.surf, (255, 255, 255), rect)

    def maj_taille_surf(self, level):
        """ Mettre à jour la taille de la surface en
            fonction du niveau.
        """
        width, height = level.tilemap.width, level.tilemap.height
        width, height = width*16, height*16
        self.surf = pygame.Surface((width, height))
        self.surf.fill((0, 0, 0))
        self.surf.set_colorkey((0, 0, 0))
        self.afficher()
