from contextlib import asynccontextmanager
from collections.abc import AsyncIterator

from fastapi import FastAPI

from biblioteca_api.database import create_db_and_tables
from biblioteca_api.routers import autores, libros, prestamos, socio_prestamos, socios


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

app.include_router(autores.router)
app.include_router(libros.router)
app.include_router(socios.router)
app.include_router(prestamos.router)
app.include_router(socio_prestamos.router)
