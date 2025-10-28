# app/api/juzgados.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..core.config import SessionLocal
from ..models import Juzgado

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/juzgados")
def listar_juzgados(db: Session = Depends(get_db)):
    juzgados = db.query(Juzgado).all()
    return [
        {
            "id": j.id_juzgado,
            "nombre": j.juzgado_nombre,
            "detalles": j.juzgado_detalles
        }
        for j in juzgados
    ]
