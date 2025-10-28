from sqlalchemy import Column, Integer, String, Date, Numeric, Boolean, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .core.config import Base

#REPRESENTA LOS USUARIOS
class User(Base): 
    __tablename__ = 'usuario'
    id_usuario = Column(Integer, primary_key=True, index=True, autoincrement=True)
    usuario = Column(String, unique=True, nullable=False, index=True)
    contrasena = Column(String, nullable=False)
    nombres = Column(String)
    correo_electronico = Column(String, unique=True)
    telefono = Column(Integer)
    cargo = Column(String)
    # 👇 Nueva relación con juzgado
    id_juzgado = Column(Integer, ForeignKey("juzgado.id_juzgado"), nullable=True)
    # Relación ORM para acceder al juzgado
    juzgado = relationship("Juzgado", back_populates="usuarios")
    #created_at = Column(DateTime(timezone=True), server_default=func.now())

#REPRESENTA LOS BIENES MOBILIARIOS
class Bien(Base):
    __tablename__ = 'bien_mobiliario'
    id_bien = Column(Integer, primary_key=True, index=True)
    codigo_patrimonial = Column(String, unique=True, nullable=False, index=True)
    codigo_inventario = Column(String, nullable=True) #DEBERIA SER OBLIGARIO OSEA FALSE 
    codigo_barras = Column(String, nullable=True) #DEBERIA SER OBLIGATORIO OSEA FALSE
    bien_descripcion = Column(Text, nullable=False)
    id_categoria = Column(Integer)
    id_marca = Column(Integer)
    id_modelo = Column(Integer)
    num_serie = Column(String)
    fecha_adquisicion = Column(Date) #TIMESTAMP
    valor_adaquisicion = Column(Numeric(12,2)) #DECIMAL 
    id_estado = Column(Integer)
    id_juzgado = Column(Integer)
    id_usuario = Column(Integer) #(Integer, primary_key=True, index=True, autoincrement=True)
    activo = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    movimiento = relationship('Movimiento', back_populates='bien')

#REPRESENTA MOVIMIENTO DE UN BIEN
class Movimiento(Base):
    __tablename__ = 'movimiento'
    id_movimiento = Column(Integer, primary_key=True, index=True)
    tipo_movimiento = Column(String)
    origen = Column(String) #consultar si va en la base datos ? porque en el bien cuando registra va va su origen de ubicacion-juzgado
    id_juzgado = Column(Integer) #destino
    fecha_movimiento = Column(DateTime(timezone=True))#TIMESTAMP
    id_usuario = Column(Integer) #responsable
    persona_recibe = Column(String)
    observaciones = Column(Text) #en mi bd es varchar->string
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    id_bien = Column(Integer, ForeignKey("bien_mobiliario.id_bien"))
    bien = relationship('Bien', back_populates='movimiento')
    
#REPRESENTA LA UBICACION 
class Juzgado(Base):
    __tablename__ = "juzgado"
    id_juzgado = Column(Integer, primary_key=True, index=True)
    juzgado_nombre = Column(String, nullable=False)
    juzgado_detalles = Column(String, nullable=True)
    id_distrito = Column(Integer, ForeignKey('id_distrito', ondelete='CASCADE'))

    # 👇 Relación inversa
    usuarios = relationship("User", back_populates="juzgado")

class Provincia(Base):
    __tablename__ = "provincia"
    id_provincia = Column(Integer, primary_key=True, index=True)
    prov_nombre = Column(String, nullable=False)

class Distrito(Base):
    __tablename__ = "distrito"
    id_distrito = Column(Integer, primary_key=True, index=True)
    distrito_nombre = Column(String, nullable=False)
    id_provincia = Column(Integer, ForeignKey('id_provincia', ondelete='CASCADE'))

class Categoria(Base):
    __tablename__ = "categoria"
    id_categoria = Column(Integer, primary_key=True, index=True)
    categoria_nombre = Column(String, nullable = False)
    categoria_descripcion = Column(String, nullable=False)
    stock_minimo = Column(Integer, nullable=False) # ES NUMERIC EN MI BASE

class Marca(Base):
    __tablename__ = "marca"
    id_marca = Column(Integer, primary_key=True, index=True)
    marca_nombre = Column(String, nullable=False)

class Modelo(Base):
    __tablename__ = "modelo"
    id_modelo = Column(Integer, primary_key=True, index=True)
    modelo_nombre = Column(String, nullable=False)

class Reporte(Base):
    __tablename__ = "reporte"
    id_reporte = Column(Integer, primary_key=True, index=True)
    id_bien = Column(Integer, ForeignKey('id_bien',ondelete='CASCADE' ))

class Alerta(Base):
    __tablename__ = "alerta_stock"
    id_alerta = Column(Integer, primary_key=True, index=True) 
    id_categoria = Column(Integer, ForeignKey('id_categoria', ondelete='CASCADE'))
    stock_minimo = Column(String, nullable=False)
    stock_actual = Column(String, nullable=False)
    stock_alerta = Column(String, nullable=False)

class Estado(Base):
    __tablename__ = "estado"
    id_estado = Column(Integer, primary_key=True, index=True)
    estado_detalle = Column (String, nullable=False)
    #procentaje_referencial = Column (Date) #EN MI BASE ES DECIMAL

