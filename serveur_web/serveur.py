import uvicorn
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from serveur_web.comptes import Comptes
from serveur_web.level import NiveauBD

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI()
templates = Jinja2Templates(directory=Path(BASE_DIR, 'templates'))
cpt = Comptes('comptes.db')
niv = NiveauBD('comptes.db')

def utilisateur_connecte(request:Request) -> str:
    """ Retourne le pseudo de l'utilisateur connecté. """
    ticket = request.cookies.get("jeton-utilisateur", "")
    return cpt.obtenir_pseudo(ticket)

@app.get('/')
def page_accueil(request:Request):
    pseudo = utilisateur_connecte(request)

    if pseudo == 'inconnu':
        return RedirectResponse('/login', status_code=303)

    return templates.TemplateResponse(
        request=request,
        name='accueil.html',
        context={'pseudo': pseudo}
    )

app.mount('/static', StaticFiles(directory=Path(BASE_DIR, 'static')), name='static')

@app.get('/register')
def page_creation(request:Request) -> str:
    pseudo = utilisateur_connecte(request)

    if pseudo != 'inconnu':
        return RedirectResponse('/', status_code=303)

    return templates.TemplateResponse(request=request, name='page_creation.html')

@app.get('/login')
def page_login(request:Request) -> str:
    pseudo = utilisateur_connecte(request)

    if pseudo != 'inconnu':
        return RedirectResponse('/', status_code=303)

    return templates.TemplateResponse(request=request, name='compte_logIn.html')

@app.post('/login')
async def connexion(
                    request:Request,
                    pseudo: str = Form(...),
                    mot_de_passe: str = Form(...)
    ):
    ticket = cpt.se_connecter(pseudo, mot_de_passe)

    if ticket == None:
        return templates.TemplateResponse(
            request=request,
            name='bienvenue.html',
            context={
                'message': 'Échec de la connexion',
                'description': 'Pseudo ou mot de passe incorrecte',
            }
        )

    resp = RedirectResponse('/', status_code=303)
    resp.set_cookie(key="jeton-utilisateur", value=str(ticket), httponly=True, samesite='lax')
    print(f'{pseudo} vient de se connecter')
    return resp

@app.get('/logout')
async def deconnexion(request:Request):
    ticket = request.cookies.get("jeton-utilisateur", "")
    print(f"Déconnecte {cpt.obtenir_pseudo(ticket)}")
    cpt.supprimer_ticket(ticket)

    resp = RedirectResponse('/login', status_code=303)
    resp.delete_cookie("jeton-utilisateur")
    return resp

@app.get('/level_creator')
def page_login(request:Request) -> str:
    return templates.TemplateResponse(request=request, name='createur_niveaux.html')

# TODO: route pour envoyer un niveau

@app.post('/welcome')
async def page_bienvenue( request:Request,
                    pseudo: str = Form(...),
                    mot_de_passe: str = Form(...)
    ) -> str:
    pseudo = pseudo.lower().strip()

    if cpt.creer(pseudo, mot_de_passe):
        ticket = cpt.se_connecter(pseudo, mot_de_passe) # celui la passe crème.

        print(f'Le compte {pseudo} a été créé avec succès')
        resp = templates.TemplateResponse(
            request=request,
            name='bienvenue.html',
            context={
                'message': 'Compte créé avec succès !',
                'description': f'Bienvenue sur Plumber Bros, {pseudo} !'
            }
        )
        resp.set_cookie(key="jeton-utilisateur", value=str(ticket), httponly=True, samesite='lax')
        return resp

    return templates.TemplateResponse(
        request=request,
        name='bienvenue.html',
        context={
            'message': 'Erreur lors de la création du compte.',
            'description': 'Ce pseudo est peut-être déjà utilisé.'
        }
    )
