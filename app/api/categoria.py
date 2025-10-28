# app/api/categoria.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..core.config import SessionLocal
from ..models import Categoria

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/categoria")
def listar_categoria(db: Session = Depends(get_db)):
    categoria= db.query(Categoria).all()
    return [
        {
            "id": c.id_categoria,
            "nombre": c.categoria_nombre,
            "detalles": c.categoria_descripcion
        }
        for c in categoria
    ]
