from pydantic import BaseModel, Field
from typing import Optional
from datetime import date, datetime

class UserCreate(BaseModel):
    nombres: Optional[str]
    usuario: str
    correo_electronico: Optional[str]
    telefono: str
    contrasena: str
    cargo: str  # agregamos cargo para controlar validaciones condicionales
    id_juzgado: Optional[int] = None  #en todo registro los campos son obligatorio, no aplica para todos los usuarios. 
                                       #por ejemplo, si algunos pertenecen a diferentes áreas y no a un juzgado, 
                                       #entonces hacerlo obligatorio podría bloquear el registro.
                                       #mantener algunos campos "opcionales-NONE" pero validar manualmente según el tipo de usuario.

class UserOut(BaseModel):
    id_usuario: int
    usuario: str
    nombres: Optional[str]
    telefono: int #numeric
    correo_electronico: Optional[str]
    cargo: str
    id_juzgado: Optional[int] = None
    class Config:
        from_attributes = True

class BienCreate(BaseModel):
    cod_patrimonial: str
    cod_inventario: Optional[str] = None
    cod_barras: Optional[str] = None
    bien_descripcion: str
    id_categoria: Optional[int] = None
    id_marca: Optional[int] = None
    id_modelo: Optional[str] = None
    num_serie: Optional[str] = None
    fecha_adquisicion: Optional[datetime] = None
    valor_adquisicion: Optional[float] = 0.0
    id_estado: Optional[int] = None #aca debe ir las opciones excelente, bueno, regular y malo  
    id_juzgado: Optional[int] = None # aca debde de la unica opcion por defecto de Almacén Central - Corte Superior de Huaura
    id_usario: Optional[int] = None

class BienOut(BienCreate):
    id: int
    activo: bool
    created_at: datetime #dato een db es TimesTamp
    class Config:
        from_attributes = True

class MovimientoCreate(BaseModel):
    bien_id: int
    tipo: str
    origen: Optional[str] = None
    destino: Optional[str] = None
    fecha: Optional[datetime] = None
    responsable: Optional[str] = None
    persona_recibe: Optional[str] = None
    observaciones: Optional[str] = None

class MovimientoOut(MovimientoCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class AlertaCreate(BaseModel):
    id_categoria: Optional[int] = None
    stock_minimo: Optional[str] = None
    stock_actual: Optional[str] = None
    stock_alerta: Optional[str] = None

class AlertaOut(AlertaCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class ReporteCreate(BaseModel):
    id_bien: Optional[int] = None
    id_movimiento: Optional[int] = None
    fecha_reporte: Optional[datetime] = None 

class ReporteOut(ReporteCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class MarcaCreate(BaseModel):
    marca_nombre:str

class MarcaOut(MarcaCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class ModeloCreate(BaseModel):
    marca_modelo:str    

class ModeloOut(MarcaCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class EstadoCreate(BaseModel):
    estado_detalle: str
    porcentaje_referencial: Optional[float]

class EstadoOut(EstadoCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class ProvinciaCreate(BaseModel):
    prov_nombre: str

class ProvinciaOut(ProvinciaCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class DistritoCreate(BaseModel):
    distrito_nombre: str
    id_provincia: Optional[int] = None

class DistritoOut(DistritoCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class JuzgadoCreate(BaseModel):
    juzgado_nombre: str
    juzgado_detalle:str
    id_distrito:Optional[int] = None

class JuzgadoOut(JuzgadoCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class CategoriaCreate(BaseModel):
    categoria_nombre:str
    categoria_descripcion:str
    stock_minimo:Optional[float] = '3'

class CategoriaOut(CategoriaCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True