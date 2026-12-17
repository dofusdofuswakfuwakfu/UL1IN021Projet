import sqlite3
from maths import * # does this werk

class Niveau:
    """ """
    def __init__(self, height = 16):
        self.tilemap = []           # Y-majeur
        self.width, self.height = 0, height
        for y in range(height):
            self.tilemap.append([])

        # TODO: list of all mah opps

    def collision(self, point: Vector) -> bool:
        """ Vérifie s'il y a eu collisions entre un point et le mur """
        x, y = int(point.x // 16), int(point.y // 16) # On assume qu'un tile fait 16x16 pixels
        if y < 0 or y >= self.height:
            return False # lol nop
        print(x,y, self.tilemap[15][0])
        if x < 0 or x >= self.width:
            return False # lmao
        return self.tilemap[y][x] != 0 # TODO: we could do one better :(
    
    def etendre(self, colonnes: int):
        """ Ajoute n colonnes au niveau """
        assert colonnes >= 0
        self.width += colonnes
        for _ in range(colonnes):
            for y in range(self.height - 3):
                self.tilemap[y].append(0)
            for y in range(3):
                self.tilemap[y + self.height - 3].append(67)
