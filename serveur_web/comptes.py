
import sqlite3
from argon2 import PasswordHasher
from pathlib import Path
import uuid

BASE_DIR = Path(__file__).resolve().parent

ph = PasswordHasher()

class Comptes:
    def __init__(self, database) -> None:
        self.con = sqlite3.connect(Path(BASE_DIR, database))
        self.cur = self.con.cursor()

        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS Ticket(
            token               BLOB,
            pseudo              VARCHAR(20),
            PRIMARY KEY         (token)
        );
        """);
        self.cur.execute("""CREATE TABLE IF NOT EXISTS Compte(
            cpt_pseudo          VARCHAR(20),
            cpt_mdp             VARCHAR(255),
            cpt_score_j         INT,
            cpt_score_c         INT,
            PRIMARY KEY         (cpt_pseudo)
        );""")

    def __str__(self) -> list:
        """ Affiche l'ensemble de comptes crées sur le site.
        """
        res = self.cur.execute("SELECT * FROM Compte")
        return str(res.fetchall())

    def creer(self, pseudo: str, mdp: str) -> bool:
        """ Fonction pour créer un compte à partir d'un pseudo et un mot de
            passe à définir par l'utilisateur.
            Retourne False si le pseudo est déjà dans la base de données,
            True sinon.
        """

        # Verification de l'unicité du pseudo
        res = self.cur.execute("SELECT * FROM Compte \
                                WHERE LOWER(cpt_pseudo) = :pseudo", \
                                {'pseudo' : pseudo.lower()})
        if res.fetchall() != []:
            return False

        nv_mdp = ph.hash(mdp)
        params = {'pseudo': pseudo.lower().strip(), 'mdp': nv_mdp}
        self.cur.execute("INSERT INTO Compte VALUES(:pseudo, :mdp, 0, 0)", params)
        self.con.commit()
        return True

    def supprimer(self, pseudo: str) -> bool:
        """ Supprime un compte depuis son pseudo.
            Retourne True si la suppression est réussie, False sinon.
            
            TODO: mettre à jour la base de données niveaux
            lorsque le compte est supprimé.
        """
        params = {'pseudo' : pseudo}
        # TODO: supprimer les tickets associé à l'utilisateur
        res = self.cur.execute("DELETE FROM Compte WHERE cpt_pseudo = :pseudo", params)
        self.con.commit()
        return True
    
    # XXX: créer un compte devrait probablement donner un ticket à l'utilisateur
    def nouveau_ticket(self, pseudo: str) -> uuid.UUID:
        ticket = uuid.uuid7()

        self.cur.execute("INSERT INTO Ticket VALUES (:ticket, :pseudo)", {
            'ticket': ticket.bytes,
            'pseudo': pseudo
        })
        self.con.commit()
        return ticket

    def se_connecter(self, pseudo: str, mdp: str) -> uuid.UUID | NoneType:
        """ Retourne un nouveau jeton/UUID (qui est donc toujours 'truthy') 
        si le pseudo et le mot de passe correspondent dans la BD, None 
        sinon.
        """
        print("un petit login")
        res = self.cur.execute("""SELECT * FROM Compte WHERE
                                (cpt_pseudo = :pseudo)
                                """, {'pseudo' : pseudo})
        cpt_user = res.fetchone()
        if cpt_user == None:
            return None
        mdp_hashed = cpt_user[1]
        try:
            ph.verify(mdp_hashed, mdp)
            return self.nouveau_ticket(pseudo)
        except Exception:
            return None

# Tests
if __name__ == '__main__':
    cpt = Comptes('comptes.db')
    print(cpt)
    cpt.creer('compte1', 'l123456789')
    cpt.creer('compte2', 'hathathat1')
    cpt.creer('miaou', 'l123456789')
    print(cpt)
    print(cpt.se_connecter('compte1', 'l123456789'))
    print(cpt.se_connecter('miaou', 'l123456789'))
    print(cpt.se_connecter('compte1', 'hathathat1'))
    cpt.supprimer('compte1')
    cpt.supprimer('compte2')
    cpt.supprimer('miaou')
    print(cpt)
