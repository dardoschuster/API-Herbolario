from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from routes.route import router
from starlette.middleware.cors import CORSMiddleware

app = FastAPI()

# Clonando el repositorio a ver si funciona

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Montar la carpeta 'static' para servir archivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(router)

