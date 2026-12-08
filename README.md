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
biblioteca_api/
├── main.py                 # Aplicación FastAPI
├── database.py             # Motor, sesiones y creación de tablas
├── models/                 # Entidades y relaciones
├── schemas/                # Esquemas de entrada y salida
├── routers/                # Endpoints REST y dependencias HTTP
├── services/               # Casos de uso y reglas de negocio
└── repositories/           # Consultas y operaciones de persistencia
tests/                      # Pruebas automatizadas
main.py                     # Punto de entrada alternativo
requirements.txt
```

Los routers delegan los casos de uso a los servicios. Los servicios aplican las
reglas de negocio y coordinan transacciones; los repositorios encapsulan el
acceso a SQLModel. Los modelos representan las tablas y los schemas definen los
datos de entrada y salida de la API. Los errores de servicio se convierten a
respuestas HTTP en la aplicación.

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
