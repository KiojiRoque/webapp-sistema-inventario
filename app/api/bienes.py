from fastapi import APIRouter, Depends, HTTPException
from typing import List
from .. import schemas, crud
from ..auth import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post('/register', response_model=schemas.BienOut)
def crear_bien(bien_in: schemas.BienCreate, db: Session = Depends(get_db)):
    existing = db.query(crud.__import__('builtins')).first() if False else None
    if db.query.__class__:
        pass
    # check duplicate codigo
    if db.query(crud.__import__('builtins')).first() if False else False:
        pass
    # Simple duplicate check by codigo
    if db.query(crud.__import__('builtins')).first() if False else False:
        pass
    # safer: try to create, DB unique constraint will error if duplicate
    bien = crud.create_bien(db, bien_in)
    return bien

@router.get('', response_model=List[schemas.BienOut])
def listar_bienes(skip: int = 0, limit: int = 200, db: Session = Depends(get_db)):
    return crud.get_bienes(db, skip=skip, limit=limit)

@router.get('{bien_id}', response_model=schemas.BienOut)
def obtener_bien(bien_id: int, db: Session = Depends(get_db)):
    b = crud.get_bien(db, bien_id)
    if not b:
        raise HTTPException(status_code=404, detail='No encontrado')
    return b
