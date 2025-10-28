# app/api/provincia.py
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

@router.get("/provincia")
def listar_juzgados(db: Session = Depends(get_db)):
    provincia = db.query(Provincia).all()
    return [
        {
            "id": j.id_juzgado,
            "nombre": j.juzgado_nombre,
            "detalles": j.juzgado_detalles
        }
        for j in juzgados
    ]
