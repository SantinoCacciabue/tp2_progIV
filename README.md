# Biblioteca API
Para iniciar: python -m pip install -r requirements.txt y python -m uvicorn main:app --reload. Swagger queda disponible en /docs.




API REST para administrar autores, libros, socios y préstamos de una biblioteca. Implementada con FastAPI, SQLModel y SQLite.

## Tecnologías

- Python 3.10 o superior.
- FastAPI y Pydantic para la API y validación.
- SQLModel/SQLAlchemy para el ORM.
- SQLite como base de datos.
- Pytest, FastAPI TestClient y Coverage para pruebas.

## Estructura

```text
main.py                     # Aplicación FastAPI
dependencies.py             # Inyección de sesiones, repositorios y servicios
models/                     # Entidades SQLModel y relaciones
repository/                 # Consultas, persistencia y base de datos
services/                   # Casos de uso y reglas de negocio
routers/                    # Endpoints REST
│   └── model/              # Esquemas de entrada y salida de la API
tests/                      # Pruebas automatizadas
requirements.txt
```

Los routers reciben las peticiones HTTP y delegan los casos de uso a los
servicios. Los servicios aplican las reglas de negocio y coordinan los
repositorios, que encapsulan las consultas y operaciones de persistencia. Los
modelos representan las tablas y `routers/model/` contiene los esquemas de
entrada y salida. `dependencies.py` conecta las capas con la inyección de
dependencias de FastAPI.

## Instalación

Se recomienda crear y activar un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Base de datos

Por defecto, la API crea `biblioteca.db` en el directorio desde donde se ejecuta. Para elegir otra ubicación, definir `BIBLIOTECA_DATABASE_URL`, por ejemplo:

```powershell
$env:BIBLIOTECA_DATABASE_URL = "sqlite:///./mi_biblioteca.db"
```

Las tablas se crean al iniciar la aplicación. Los tests utilizan una base SQLite en memoria independiente.

## Ejecutar la API

Desde la raíz del proyecto:

```powershell
uvicorn main:app --reload
```

## Endpoints

- `/autores`: CRUD de autores.
- `/libros`: CRUD de libros, filtro `?disponibles=true` y asociación de autores.
- `/socios`: CRUD de socios y consulta de sus préstamos (`?activos=true`).
- `/prestamos`: alta, consulta y devolución de préstamos.

Los préstamos aplican un máximo de tres activos por socio, descuentan/reponen stock, vencen a los 14 días y calculan una multa de $100 por cada día de atraso.

## Tests

```powershell
python -m pytest
python -m coverage run -m pytest
python -m coverage report --fail-under=80
```

## Swagger

Con la API en ejecución, abrir [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) para consultar e interactuar con la documentación Swagger. La especificación OpenAPI está disponible en `/openapi.json`.
