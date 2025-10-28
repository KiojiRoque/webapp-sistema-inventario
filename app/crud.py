from sqlalchemy.orm import Session
from . import models, schemas
from passlib.context import CryptContext
from datetime import datetime

pwd_context = CryptContext(schemes=['pbkdf2_sha256'], deprecated='auto')
# Users
def create_user(db: Session, user: schemas.UserCreate):
    if not isinstance(user.contrasena, str):
        raise ValueError(f"La contraseña no es una cadena de texto válida: {user.contrasena}")

    # Truncar a 72 caracteres como recomienda bcrypt
    contrasena_segura = user.contrasena[:72]
    hashed = pwd_context.hash(contrasena_segura)
    db_user = models.User(usuario=user.usuario, contrasena=hashed, telefono=user.telefono, id_juzgado=user.id_juzgado,
                           nombres=user.nombres, correo_electronico=user.correo_electronico)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.usuario == username).first()

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

# Bienes
def create_bien(db: Session, bien_in: schemas.BienCreate):
    db_bien = models.Bien(
        codigo=bien_in.codigo,
        codigo_inventario=bien_in.codigo_inventario,
        codigo_barras=bien_in.codigo_barras,
        descripcion=bien_in.descripcion,
        categoria=bien_in.categoria,
        marca=bien_in.marca,
        modelo=bien_in.modelo,
        serie=bien_in.serie,
        fecha_adquisicion=bien_in.fecha_adquisicion,
        valor=bien_in.valor,
        estado=bien_in.estado,
        ubicacion=bien_in.ubicacion,
        responsable=bien_in.responsable
    )
    db.add(db_bien)
    db.commit()
    db.refresh(db_bien)
    return db_bien

def get_bienes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Bien).filter(models.Bien.activo==True).offset(skip).limit(limit).all()

def get_bien(db: Session, bien_id: int):
    return db.query(models.Bien).filter(models.Bien.id==bien_id).first()

# Movimientos
def create_movimiento(db: Session, movimiento_in: schemas.MovimientoCreate):
    db_mov = models.Movimiento(
        bien_id=movimiento_in.bien_id,
        tipo=movimiento_in.tipo,
        origen=movimiento_in.origen,
        destino=movimiento_in.destino,
        fecha=movimiento_in.fecha,
        responsable=movimiento_in.responsable,
        persona_recibe=movimiento_in.persona_recibe,
        observaciones=movimiento_in.observaciones
    )
    db.add(db_mov)
    db.commit()
    db.refresh(db_mov)
    return db_mov

def get_movimientos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Movimiento).offset(skip).limit(limit).all()
