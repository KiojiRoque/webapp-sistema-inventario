from fastapi import APIRouter, Depends, HTTPException
from typing import List
from .. import schemas, crud
from ..auth import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post('', response_model=schemas.MovimientoOut)
def crear_movimiento(mov: schemas.MovimientoCreate, db: Session = Depends(get_db)):
    # check bien exists
    from ..models import Bien
    bien = db.query(Bien).filter(Bien.id == mov.bien_id).first()
    if not bien:
        raise HTTPException(status_code=404, detail='Bien no encontrado')
    m = crud.create_movimiento(db, mov)
    return m

@router.get('', response_model=List[schemas.MovimientoOut])
def listar_movimientos(skip: int = 0, limit: int = 200, db: Session = Depends(get_db)):
    return crud.get_movimientos(db, skip=skip, limit=limit)
