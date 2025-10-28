# Inventario - Proyecto generado
Proyecto básico con FastAPI + PostgreSQL usando tu `index.html` (Option A).

## Estructura
- app/
  - main.py
  - core/config.py
  - models.py
  - schemas.py
  - crud.py
  - auth.py
  - api/
    - bienes.py
    - usuarios.py
    - movimientos.py
  - templates/index.html  (tu archivo HTML adaptado)
  - static/ (tu JS/CSS si es necesario)
- requirements.txt
- .env

## Cómo usar (local)
1. Crear la base de datos PostgreSQL y el usuario (ajusta si es necesario):
   ```sql
   CREATE DATABASE inventario_db;
   -- usando el usuario postgres (o crea uno nuevo)
   ```
2. Crear un virtualenv e instalar dependencias:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Exportar variables de entorno o editar `.env`.
4. Ejecutar la app:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```
5. Abrir `http://localhost:8000` para ver tu frontend (index.html) y usar la API en `/api/...`.

## Notas
- Este proyecto es un esqueleto funcional. Revisa `app/auth.py` para cambiar la configuración JWT.
- Para producción, usa Alembic para migraciones y no uses `create_all` en caliente.
