# Plumber Bros

## À propos

Ce projet a été réalisé pour l'UE UL1IN021 à Sorbonne Université, par Aaron (@dofusdofuswakfuwakfu et @seija-amanojaku), Ashton (@ashtonca) et Louis (@lolou30).

**Plumber Bros** est un platformer fortement inspiré par *Super Mario Bros*. Il possède de ce fait un créateur de niveaux que l'on peut visiter via une page web, où la création d'un compte est nécessaire. Les utilisateurs peuvent eux-mêmes soumettre leurs propres niveaux.

Le projet nécessite une **Raspberry Pi**. Il utilise des capteurs donc ne peut être lancé sur un ordinateur typique (normalement).

## Matériel et branchement

### WIP

## Installation

```bash
# Étape 1 : Cloner le projet
git clone https://github.com/dofusdofuswakfuwakfu/UL1IN021Projet
cd UL1IN021Projet

# Étape 2 (facultative mais conseillée) : Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate

# Étape 3 : Installer les librairies
python -m pip install -r requirements.txt
python -m pip install RPi.GPIO grove.py
```

## Utilisation

### À FAIRE SÉPARÉMENT

```bash
# Lancer le jeu
python game.py
```

```bash
# Lancer le serveur
python serveur_exec.py
```

## Arborescence
```bash
UL1IN021Projet
├── diaporama.py            # Sélecteur de niveaux sur le mini-écran
├── etats.py                # États du jeu (e.g. Menu, Jeu...)
├── game.py                 # Lanceur du jeu
├── interface.py            # Élements d'interface (Boutons)
├── main.py                 # Tests faits pour un TD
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
│   └── templates           # Pages HTML
└── texte.py                # Différents niveaux du jeu
```

## Fonctionnalités

| Numéro | Description                                                                                                                | État                                                                          | Responsable(s) | Agit sur                                     |
| ------ | -------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | -------------- | -------------------------------------------- |
| F1     | Le raspberry affiche le jeu sur l'écran branché à la Raspberry Pi. Le jeu possède différents états.                        | Fini                                                                          | Ashton         | Raspberry Pi, écran typique                  |
| F2     | L'utilisateur peut déplacer le joueur (gauche, droite, saut) en fonction des données captées via le joystick et le bouton. | Presque fini (Il manque l'emploi capteurs)                                    | Aaron          | Raspberry Pi, Joystick, Bouton               |
| F3     | L'utilisateur revient au départ lorsqu'il perd (touche un obstacle) et cela provoque un bruit du buzzer.                   | Presque fini (Il manque le bruit du buzzer)                                   | Louis          | Raspberry Pi, Buzzer                         |
| F4     | L'utilisateur peut choisir un niveau sur l'écran 128x128.                                                                  | En cours (n'est pas mis dans la boucle du jeu encore)                         | Louis          | Raspberry Pi, écran 128x128, base de données |
| F5     | L'utilisateur peut créer un niveau sur une page web. Il a une sélection de plateformes pré-définies qu'il peut ajouter.    | Presque fini (Il ne permet pas encore d'enregistrer directement dans la base) | Ashton, Aaron  | Raspberry Pi, base de données, site web      |
| F6     | L'utilisateur peut créer un compte ou se connecter.                                                                        | Fini                                                                          | Ashton, Louis  | Raspberry Pi, base de données, site web      |
| F7     | Lorsque le joueur perd, l'écran 128x128 montre un affichage "Game Over" où il peut choisir de réinitialiser ou quitter.    | Presque fini (rien n'est affiché sur l'écran 128x128, mais elle fonctionne)   | Ashton         | Raspberry Pi, écran 128x128,                 |