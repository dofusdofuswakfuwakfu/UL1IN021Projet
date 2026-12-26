import time

from PIL import Image, ImageDraw, ImageFont
from grove.grove_thumb_joystick import GroveThumbJoystick

from screen import Display


WIDTH = 128
HEIGHT = 128

# Vitesse de l'animation a ajuster
STEP = 4
DELAY = 0.015

# Joystick branche sur A0
JOYSTICK_PORT = 0

# a ajuster apres tests aussi
SEUIL_GAUCHE = 350
SEUIL_DROITE = 650
SEUIL_CENTRE_MIN = 400
SEUIL_CENTRE_MAX = 600

#création de la class Diaporama

class Diaporama:

    def __init__(self, textes):

        self.textes = list(textes)

        self.index = 0

        self.ecran = Display()

        self.joystick = GroveThumbJoystick(JOYSTICK_PORT)

        self.police = ImageFont.load_default()

        self.images = [
            self.creer_image(texte)
            for texte in self.textes
        ]

        if self.images:
            self.afficher_image(self.images[0])

        else:
            self.afficher_image(
                Image.new("1", (WIDTH, HEIGHT), 0)
            )

#texte vers image

    def creer_image(self, texte):

        image = Image.new(
            "1",
            (WIDTH, HEIGHT),
            0
        )

        dessin = ImageDraw.Draw(image)

        lignes = str(texte).split("\n")

        y = 20

        for ligne in lignes:

            dessin.text(
                (5, y),
                ligne,
                font=self.police,
                fill=1
            )

            y += 15

        return image

#image sur l'ecran

    def afficher_image(self, image):

        pixels = image.load()

        for y in range(HEIGHT):

            ligne = self.ecran.modifie_ligne(y)

            for x in range(WIDTH):

                ligne[x] = 1 if pixels[x, y] else 0

        self.ecran.push()

#animation transition

    def transition(self, nouvel_index, direction):

        ancienne_image = self.images[self.index]

        nouvelle_image = self.images[nouvel_index]

        # 1: suivant, -1: precedant

        for offset in range(0, WIDTH + 1, STEP):

            image = Image.new(
                "1",
                (WIDTH, HEIGHT),
                0
            )

            if direction == 1:

                # niveau vers la gauche
                image.paste(
                    ancienne_image,
                    (-offset, 0)
                )

                # niveau vers la gauche
                image.paste(
                    nouvelle_image,
                    (WIDTH - offset, 0)
                )

            else:

                # niveau vers la gauche
                image.paste(
                    ancienne_image,
                    (offset, 0)
                )

                # niveau vers la gauche
                image.paste(
                    nouvelle_image,
                    (-WIDTH + offset, 0)
                )

            self.afficher_image(image)

            time.sleep(DELAY)

        self.index = nouvel_index

        self.afficher_image(
            self.images[self.index]
        )

#niveau suivant

    def suivant(self):

        if self.index < len(self.images) - 1:

            self.transition(
                self.index + 1,
                1
            )

#nivea d'avant

    def precedent(self):

        if self.index > 0:

            self.transition(
                self.index - 1,
                -1
            )

#joystick

    def lire_joystick(self):

        x, y = self.joystick.value

        # L'axe horizontal est suppose etre x. sinon les directions sont inversees

        if x < SEUIL_GAUCHE:
            return "gauche"

        if x > SEUIL_DROITE:
            return "droite"

        if SEUIL_CENTRE_MIN <= x <= SEUIL_CENTRE_MAX:
            return "centre"

        return "intermediaire"

#boucle

    def lancer(self):

        joystick_relache = True

        while True:

            direction = self.lire_joystick()

            if direction == "centre":

                joystick_relache = True

            elif joystick_relache:

                if direction == "droite":

                    self.suivant()
                    joystick_relache = False

                elif direction == "gauche":

                    self.precedent()
                    joystick_relache = False

            time.sleep(0.05)