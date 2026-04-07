from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from config.database import engine, Base
from routers import auth_routes, book_routes, cd_routes
import os

app = FastAPI(title="Bibliothèque Familiale")

# Création automatique des tables
Base.metadata.create_all(bind=engine)

# Templates et statiques
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Routes
app.include_router(auth_routes.router)
app.include_router(book_routes.router)
app.include_router(cd_routes.router)

@app.get("/")
def home(request):
    return templates.TemplateResponse("base.html", {"request": request})

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
