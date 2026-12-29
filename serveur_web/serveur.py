import uvicorn
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from comptes import Comptes

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI()
templates = Jinja2Templates(directory=Path(BASE_DIR, 'templates'))
cpt = Comptes('comptes.db')

app.mount('/static', StaticFiles(directory=Path(BASE_DIR, 'static')), name='static')

@app.get('/register')
def page_creation(request:Request) -> str:
    return templates.TemplateResponse(request=request, name='page_creation.html')

@app.get('/login')
def page_login(request:Request) -> str:
    return templates.TemplateResponse(request=request, name='compte_logIn.html')

@app.get('/level_creator')
def page_login(request:Request) -> str:
    return templates.TemplateResponse(request=request, name='createur_niveaux.html')

# TODO: route pour envoyer un niveau

@app.post('/welcome')
async def page_bienvenue( request:Request,
                    pseudo: str = Form(...),
                    mot_de_passe: str = Form(...)
    ) -> str:
    
    # La vérification de l'unicité du pseudo n'est pas vérifié pour l'instant
    # sur la page de création, mais dans tous les cas le compte n'est créé sur
    # la base de données que quand c'est possible.
    if cpt.creer(pseudo, mot_de_passe):
        ticket = cpt.se_connecter(pseudo, mot_de_passe) # celui la passe crème.

        print(f'Le compte {pseudo} a été créé avec succès')
        resp = templates.TemplateResponse(request=request, name='bienvenue.html', context={'pseudo':str(ticket)})
        resp.set_cookie(key="jeton-utilisateur", value=str(ticket))
        return resp

    # TODO: remplacer ça avec un beau message d'erreur
    return templates.TemplateResponse(request=request, name='bienvenue.html', context={'pseudo': pseudo})

if __name__ == '__main__':
    uvicorn.run(
        'serveur:app',
        host="127.0.0.1",
        port=8000,
        reload=True,
        reload_includes=['*.html', '*.css', '*.js']
    )
