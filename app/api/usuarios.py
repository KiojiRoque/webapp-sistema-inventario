from fastapi import APIRouter, Depends, HTTPException
from .. import schemas, crud
from ..auth import create_access_token, get_db, authenticate_user, oauth2_scheme
from sqlalchemy.orm import Session
from app import models
from passlib.context import CryptContext

router = APIRouter()
pwd_context = CryptContext(schemes=['pbkdf2_sha256'], deprecated='auto')

@router.post('/register', response_model=schemas.UserOut)
def register(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_username(db, user_in.usuario):
        raise HTTPException(status_code=400, detail='Usuario ya existe')
    user = crud.create_user(db, user_in)
    return user

@router.post('/token')
def token(form_data: dict, db: Session = Depends(get_db)):
    # simple token endpoint expecting JSON {"username": "...", "password": "..."}
    username = form_data.get('usuario')
    password = form_data.get('contrasena')
    user = authenticate_user(db, username, password)
    if not user:
        raise HTTPException(status_code=400, detail='Credenciales inválidas')
    access = create_access_token({'sub': user.usuario})
    return {'access_token': access, 'token_type': 'bearer'}

@router.post("/login")
def login(data: dict, db: Session = Depends(get_db)):
    username = data.get("username")
    password = data.get("password")

    user = db.query(models.User).filter(models.User.usuario == username).first()
    if not user:
        raise HTTPException(status_code=400, detail="Usuario no encontrado")

    if not pwd_context.verify(password, user.contrasena):
        raise HTTPException(status_code=400, detail="Contraseña incorrecta")

    return {"message": "Inicio de sesión exitoso", "usuario": user.usuario}
