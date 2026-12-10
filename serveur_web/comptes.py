import sqlite3
from argon2 import PasswordHasher
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

ph = PasswordHasher()
con = sqlite3.connect(Path(BASE_DIR, 'comptes.db'))
cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS Compte(
            cpt_pseudo VARCHAR(20),
            cpt_mdp VARCHAR(255),
            cpt_score_j INT,
            cpt_score_c INT,
            PRIMARY KEY (cpt_pseudo)
            );""")
# TODO Table niveaux, et peut-être table sessions de jeu s'il y a le temps

def creer_cpt(pseudo: str, mdp: str) -> bool:
    """ Fonction pour créer un compte à partir d'un pseudo et un mot de
        passe à définir par l'utilisateur.
        Retourne False si le pseudo est déjà dans la base de données,
        True sinon.
    """

    # Verification de l'unicité du pseudo
    res = cur.execute("SELECT * FROM Compte WHERE LOWER(cpt_pseudo) = :pseudo", \
                     {'pseudo' : pseudo.lower()})
    if res.fetchall() != []:
        return False

    nv_mdp = hash_mdp(mdp)
    params = {'pseudo': pseudo.lower().strip(), 'mdp': nv_mdp}
    cur.execute("INSERT INTO Compte VALUES(:pseudo, :mdp, 0, 0)", params)
    con.commit()
    return True

def afficher_cpt() -> None:
    """ Affiche l'ensemble de comptes crées sur le site.
    """
    res = cur.execute("SELECT * FROM Compte")
    print(res.fetchall())
    return None

def hash_mdp(mdp: str) -> str:
    """ Fonction de hash en utilisant la librairie argon2-cffi.
    """
    res = ph.hash(mdp) # Magie
    return res

def supprimer_cpt(pseudo: str) -> bool:
    """ Supprime un compte depuis son pseudo.
        Retourne True si la suppression est réussie, False sinon.
        
        TODO: mettre à jour la base de données niveaux
        lorsque le compte est supprimé.
    """
    params = {'pseudo' : pseudo}
    res = cur.execute("DELETE FROM Compte WHERE cpt_pseudo = :pseudo", params)
    con.commit()
    return True

def se_connecter(pseudo: str, mdp: str) -> bool:
    """ Retourne True si le pseudo et le mot de passe correspondent dans la BD,
        False sinon.
    """
    res = cur.execute("""SELECT * FROM Compte WHERE
                        (cpt_pseudo = ':pseudo')
                        """, {'pseudo' : pseudo})
    cpt_user = res.fetchone()
    if cpt_user == None:
        return False
    mdp_hashed = cpt_user[1]
    try:
        ph.verify(mdp_hashed, mdp)
        return True
    except Exception:
        return False

# Tests
if __name__ == '__main__':
    afficher_cpt()
    creer_cpt('compte1', 'l123456789')
    creer_cpt('compte2', 'hathathat1')
    creer_cpt('miaou', 'l123456789')
    afficher_cpt()
    print(se_connecter('compte1', 'l123456789'))
    print(se_connecter('miaou', 'l123456789'))
    print(se_connecter('compte1', 'hathathat1'))
    supprimer_cpt('compte1')
    supprimer_cpt('compte2')
    supprimer_cpt('miaou')
    afficher_cpt()
