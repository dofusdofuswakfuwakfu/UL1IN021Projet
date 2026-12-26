from maths import *

# Paramètres de la gravité / saut (à trouver)
FORCE_GRAVITY           = +560.5
FORCE_JUMP              = -200.0
TERMINAL_VELOCITY       = 100
class Player:
    def __init__(self):
        self.pos = Vector(0, 0)
        self.dir = Vector(0, 0)
        self.acc = Vector(0, FORCE_GRAVITY)
        self.in_air = False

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
        return self.pos
