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
        self.in_air = True

    def move(self, joystick: tuple[float,float]):
        """ Applique un changement du joystick au joueur """
        self.dir.x = joystick[0]

    def death(self, spawn: tuple[float, float]):
        """ Lors de la mort, ramène le joueur au spawn point """
        self.pos = spawn
        self.dir = Vector(0, 0)

    def update(self, dt = 1 / 30):
        """ Calcule la position du joueur après {dt} secondes """
        self.dir += self.acc * dt
        if self.dir.y > TERMINAL_VELOCITY:
            self.dir.y = TERMINAL_VELOCITY
            print("buh", self.dir.y);
            self.in_air = False # TODO: collisions quand on aura un niveau

        self.pos += self.dir * dt
        npos = self.pos * self.dir * dt
        
        return self.pos