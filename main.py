from contextlib import asynccontextmanager
from collections.abc import AsyncIterator

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from repository.database import create_db_and_tables
from routers import autor, libro, prestamo, socio
from services.exceptions import ServiceError


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    create_db_and_tables()
    yield


app = FastAPI(
    title="Biblioteca API",
    description="API REST para la gestión de autores, libros, socios y préstamos.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.exception_handler(ServiceError)
async def manejar_error_de_servicio(
    _: Request, error: ServiceError
) -> JSONResponse:
    return JSONResponse(
        status_code=error.status_code,
        content={"detail": error.detail},
    )


@app.exception_handler(IntegrityError)
async def manejar_error_de_integridad(
    _: Request, error: IntegrityError
) -> JSONResponse:
    return JSONResponse(
        status_code=409,
        content={
            "detail": "Conflicto de integridad: el dato ya existe o está siendo utilizado"
        },
    )


app.include_router(autor.router)
app.include_router(libro.router)
app.include_router(socio.router)
app.include_router(prestamo.router)
