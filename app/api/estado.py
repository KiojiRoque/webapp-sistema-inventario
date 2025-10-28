# app/api/estado.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..core.config import SessionLocal
from ..models import Estado

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/estado")
def listar_estado(db: Session = Depends(get_db)):
    estado= db.query(Estado).all()
    return [
        {
            "id": e.id_estado,
            "nombre": e.estado_detalle
        }
        for e in estado
    ]
