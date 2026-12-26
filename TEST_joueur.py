# Programme de TEST du mouvement du joueur. A ne PAS exécuter.
# Please. Do not run this. すみません。。。 Por favor....
# Cependant, vous pouver utiliser ceci pour voir comment utiliser la classe Player
# (enfin toujours en WIP, j'ai besoin de copier quelques méchaniques encore)
ECRAN = (256, 240) # rien a voir avec une console n*ntendo

import pygame
from player import Player
from serveur_web.level import Niveau
pygame.init()


p = Player()
lvl = Niveau()
lvl.etendre(16)
pygame.display.set_caption("スーパーブロス")
screen = pygame.display.set_mode(ECRAN)
framerate = pygame.time.Clock()

r = True
d = (0, 0)
while r:
    framerate.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            r = False
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                p.jump()
            elif event.key == pygame.K_LEFT:
                d = (-80, 0)
            elif event.key == pygame.K_RIGHT:
                d = (+80, 0)
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                d = (0, 0)
            elif event.key == pygame.K_RIGHT:
                d = (0, 0)
    screen.fill((0,0,0))

    rect = (p.pos.x, p.pos.y, 12, 12)
    p.move(d)
    p.update(lvl)
    pygame.draw.rect(screen, (255,0,255) if lvl.collision(p.pos) else (255, 255, 255), rect)
    pygame.display.flip()

