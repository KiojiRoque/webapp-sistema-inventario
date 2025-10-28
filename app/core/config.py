# ...existing code...
import os
from dataclasses import dataclass
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.engine import URL
from dotenv import load_dotenv

load_dotenv()

# Diagnóstico .env
cwd = os.getcwd()
env_path = os.path.join(cwd, ".env")
print("=== Diagnóstico de Conexión ===")
print("cwd:", cwd)
print(".env exists:", os.path.exists(env_path))
if os.path.exists(env_path):
    b = open(env_path, "rb").read(256)
    print(".env first bytes (hex):", b.hex()[:200])
else:
    print(".env no encontrado en la carpeta de trabajo actual")

@dataclass
class Settings:
    DB_HOST: str = os.getenv("DATABASE_HOST", "localhost")
    DB_PORT: str = os.getenv("DATABASE_PORT", "5432")
    DB_NAME: str = os.getenv("DATABASE_NAME", "sistema_inventario")
    DB_USER: str = os.getenv("DATABASE_USER", "postgres")
    DB_PASS: str = os.getenv("DATABASE_PASS", "admin123456")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "cambiar_este_valor_por_un_secreto")
    
settings = Settings()
print("DB_USER repr:", repr(settings.DB_USER))
print("DB_PASS repr:", repr(settings.DB_PASS))

try:
    # Construir URL usando SQLAlchemy (maneja el escape internamente)
    url = URL.create(
        "postgresql+psycopg2",
        username=settings.DB_USER,
        password=settings.DB_PASS,
        host=settings.DB_HOST,
        port=int(settings.DB_PORT),
        database=settings.DB_NAME,
        query={"client_encoding": "utf8"},
    )
    print("Intentando conectar con URL:", str(url))

    engine = create_engine(
        url,
        echo=True,
        pool_pre_ping=True,
    )

    # Probar conexión
    with engine.connect() as conn:
        r = conn.execute(text("SELECT 1"))
        print("Conexión OK ->", list(r))

except Exception as e:
    print("Error de conexión (repr):", repr(e))
    raise

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
# ...existing code...