# Plumber Bros

## À propos

### Description

**Plumber Bros** est un platformer fortement inspiré par *Super Mario Bros*. Il possède de ce fait un créateur de niveaux que l'on peut visiter via une page web. Cette page web contient un moyen pour créer un compte et se connecter : chaque niveau est alors attribué à celui qui l'a créé. Les utilisateurs peuvent eux-mêmes soumettre leurs propres niveaux.

Le projet nécessite une **Raspberry Pi**. Il utilise des capteurs donc n'est pas fait pour être lancé sur un ordinateur "typique".

### Détails

Le projet contient deux fichiers principaux: `game.py` pour lancer le jeu et `serveur_exec.py` pour le serveur.

Le jeu contient trois niveaux de base, qui appartiennent à un compte dit fantôme. La base de données ne contient aucun autre compte ou niveau dès le départ.

### Contributeurs

- Aaron (@dofusdofuswakfuwakfu, @seija-amanojaku)
- Ashton (@ashtonca)
- Louis (@lolou30)

### Motivation

Ce projet a été réalisé pour l'UE UL1IN021 à Sorbonne Université.

## Matériel (WIP)

```python
"""
Grove Joystick  : Port A0
Grove Button    : Port D5
Grove Buzzer    : Port PWM
Grove Display   : Port I2C
"""
```

## Mode d'emploi

### Installation
```bash
# Étape 1 : Cloner le projet
git clone https://github.com/dofusdofuswakfuwakfu/UL1IN021Projet
cd UL1IN021Projet

# Étape 2 (facultative mais fortement conseillée) : Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate
# N'oubliez pas de l'activer à chaque fois

# Étape 3 : Installer les librairies
python -m pip install -r requirements.txt

# RASPBERRY PI
# Etape 4 : Installer rpi.gpio et grove.py
sudo apt-get install rpi.gpio
python -m pip install grove.py
# (voir https://github.com/Seeed-Studio/grove.py)
```

### Utilisation

**À FAIRE SÉPARÉMENT**

```bash
# Lancer le jeu
python game.py
```

```bash
# Lancer le serveur
python serveur_exec.py
```

## Structure

### Arborescence
```bash
UL1IN021Projet
├── diaporama.py            # Sélecteur de niveaux sur le mini-écran
├── etats.py                # États du jeu (e.g. Menu, Jeu...)
├── game.py                 # Lanceur du jeu
├── interface.py            # Élements d'interface (Boutons)
├── main.py                 # Tests faits pour l'écran
├── maths.py                # Classes mathématiques (not. Vector)
├── player.py               # Gestion du joueur
├── screen.py               # Gestion du mini-écran
├── serveur_exec.py         # Lanceur du serveur
├── serveur_web
│   ├── comptes.db          # Base de données (Comptes, Niveaux)
│   ├── comptes.py          # Gestion table Comptes
│   ├── level.py            # Gestion Niveaux et table respective
│   ├── niveaux
│   │   └── niveau_*.csv    # Niveaux de base du jeu
│   ├── polices
│   ├── serveur.py          # Gestion du serveur
│   ├── static
│   │   ├── css             # CSS
│   │   ├── images          # Ressources pour site/jeu
│   │   │   └── blocs
│   │   └── js              # JS
│   └── templates           # HTML
└── texte.py                # Différents niveaux du jeu
```

### Fonctionnalités

| Numéro | Description                                                                                                                | État                                                                          | Responsable(s) | Agit sur                                     |
| ------ | -------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | -------------- | -------------------------------------------- |
| F1     | Le raspberry affiche le jeu sur l'écran branché à la Raspberry Pi. Le jeu possède différents états.                        | Fini                                                                          | Ashton         | Raspberry Pi, écran typique                  |
| F2     | L'utilisateur peut déplacer le joueur (gauche, droite, saut) en fonction des données captées via le joystick et le bouton. | Presque fini (Il manque l'emploi des capteurs)                                | Aaron          | Raspberry Pi, Joystick, Bouton               |
| F3     | L'utilisateur revient au départ lorsqu'il perd (touche un obstacle) et cela provoque un bruit du buzzer.                   | Presque fini (Il manque le bruit du buzzer)                                   | Louis          | Raspberry Pi, Buzzer                         |
| F4     | L'utilisateur peut choisir un niveau sur l'écran 128x128.                                                                  | En cours (n'est pas mis dans la boucle du jeu encore)                         | Louis          | Raspberry Pi, écran 128x128, base de données |
| F5     | L'utilisateur peut créer un niveau sur une page web. Il a une sélection de plateformes pré-définies qu'il peut ajouter.    | Presque fini (Il ne permet pas encore d'enregistrer directement dans la base) | Ashton, Aaron  | Raspberry Pi, base de données, site web      |
| F6     | L'utilisateur peut créer un compte ou se connecter.                                                                        | Fini                                                                          | Ashton, Louis  | Raspberry Pi, base de données, site web      |
| F7     | Lorsque le joueur perd, l'écran 128x128 montre un affichage "Game Over" où il peut choisir de réinitialiser ou quitter.    | Presque fini (rien n'est affiché sur l'écran 128x128, mais elle fonctionne)   | Ashton         | Raspberry Pi, écran 128x128                  |
| F8     | L'utilisateur reste connecté sur le site web.                                                                               | En cours                                                                      | Aaron          | Raspberry Pi, base de données, site web      |