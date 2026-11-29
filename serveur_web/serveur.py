import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI()
templates = Jinja2Templates(directory=Path(BASE_DIR, 'templates'))

app.mount("/static", StaticFiles(directory=Path(BASE_DIR, 'static')), name="static")

@app.get("/register")
def page_creation(request:Request) -> str:
    return templates.TemplateResponse(request=request, name='page_creation.html')

@app.get("/login")
def page_login(request:Request) -> str:
    return templates.TemplateResponse(request=request, name='compte_logIn.html')

if __name__ == '__main__':
    uvicorn.run(app)