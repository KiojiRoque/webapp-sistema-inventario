from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from .core.config import engine, Base
from .api import bienes, usuarios, movimientos, juzgado, estado, categoria
import os

# Crear tablas si no existen (solo para desarrollo)
Base.metadata.create_all(bind=engine)

app = FastAPI(title='Inventario - FastAPI')

# Templates & static
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(__file__), 'templates'))
app.mount('/static', StaticFiles(directory=os.path.join(os.path.dirname(__file__), 'static')), name='static')

# Routers
app.include_router(usuarios.router, prefix='/api/usuarios', tags=['usuarios'])
app.include_router(bienes.router, prefix='/api/bien', tags=['bienes'])
app.include_router(movimientos.router, prefix='/api/movimientos', tags=['movimientos'])
app.include_router(juzgado.router, prefix="/api", tags=["Juzgados"])
app.include_router(estado.router, prefix="/api", tags=["Estado"])
app.include_router(categoria.router, prefix="/api", tags=["Categoria"])

@app.get('/', response_class=HTMLResponse)
async def index(request: Request):
    # Sirve tu index.html (Option A): el archivo está en templates/index.html
    return templates.TemplateResponse('index.html', {'request': request})
