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
        self.in_air = True

    def move(self, joystick: tuple[float,float]):
        """ Applique un changement du joystick au joueur """
        self.dir.x = joystick[0]

    def death(self, spawn: tuple[float, float]):
        """ Lors de la mort, ramène le joueur au spawn point """
        self.pos = spawn
        self.dir = Vector(0, 0)

    def update(self, level, dt = 1 / 30):
        """ Calcule la position du joueur après dt secondes,
            en prenant en compte les collisions.
        """
        self.dir.y += FORCE_GRAVITY * dt
        if self.dir.y > TERMINAL_VELOCITY:
            self.dir.y = TERMINAL_VELOCITY

        self.pos.x += self.dir.x * dt
        if level.collision(self.pos.x, self.pos.y, self.width, self.height):
            if self.dir.x > 0:
                x = int((self.pos.x + self.width - 0.001) // 16)
                self.pos.x = x * 16 - self.width
            elif self.dir.x < 0:
                x = int(self.pos.x // 16)
                self.pos.x = (x + 1) * 16
            self.dir.x = 0

        self.pos.y += self.dir.y * dt
        if level.collision(self.pos.x, self.pos.y, self.width, self.height):
            if self.dir.y > 0:
                y = int((self.pos.y + self.height - 0.001) // 16)
                self.pos.y = y * 16 - self.height
                self.in_air = False
            elif self.dir.y < 0:
                y = int(self.pos.y // 16)
                self.pos.y = (y + 1) * 16
            self.dir.y = 0
        else:
            self.in_air = True

        self.afficher()
        return self.pos

    def spawn(self, level):
        """ Met le joueur au début du niveau. """
        x, y = level.tilemap.spawn
        self.pos.x, self.pos.y = x*16, y*16
        self.dir = Vector(0, 0)
        self.in_air = False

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
