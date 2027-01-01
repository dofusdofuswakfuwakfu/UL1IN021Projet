from serveur_web.serveur import *

# Exécute le serveur à partir d'ici
if __name__ == '__main__':
    uvicorn.run(
        'serveur_web.serveur:app',
        host="127.0.0.1",
        port=8000,
        reload=True,
        reload_includes=['*.html', '*.css', '*.js']
    )
