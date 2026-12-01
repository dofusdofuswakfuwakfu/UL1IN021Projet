import uvicorn
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI()
templates = Jinja2Templates(directory=Path(BASE_DIR, 'templates'))

app.mount('/static', StaticFiles(directory=Path(BASE_DIR, 'static')), name='static')

@app.get('/register')
def page_creation(request:Request) -> str:
    return templates.TemplateResponse(request=request, name='page_creation.html')

@app.get('/login')
def page_login(request:Request) -> str:
    return templates.TemplateResponse(request=request, name='compte_logIn.html')

@app.post('/welcome')
def page_bienvenue( request:Request,
                    pseudo: str = Form(...),
                    mot_de_passe: str = Form(...)
    ) -> str:
    return templates.TemplateResponse(request=request, name='bienvenue.html', context={'pseudo': pseudo})

if __name__ == '__main__':
    uvicorn.run(
        'serveur:app',
        host="127.0.0.1",
        port=8000,
        reload=True,
        reload_includes=['*.html', '*.css', '*.js']
    )
