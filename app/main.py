import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from app.utils.exceptions import AppExceptionCase
# Importamos routers de cada servicio
from app.routers import hero, prueba_hero, team, usuario, login, utils

app = FastAPI()

templates = Jinja2Templates(directory="app/templates")
app.mount("/static" , StaticFiles(directory="app/static"), name="static")

# Controlador de excepciones
async def app_exception_handler(
    request: Request
    ,exc: AppExceptionCase
    ):
    return JSONResponse(
        status_code=exc.status_code
        ,content={"app_exception": exc.exception_case,"context": exc.context}
        )

@app.exception_handler(AppExceptionCase)
async def custom_app_exception_handler(request, e):
    return await app_exception_handler(request, e)

@app.get("/")
def read_root():
    return {"Hola": "Mundito"}

# Incluimos routers
app.include_router(usuario.router)
app.include_router(login.router)
app.include_router(utils.router)
app.include_router(team.router)
app.include_router(hero.router)
app.include_router(prueba_hero.router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)