from typing import Annotated

from fastapi import Depends
from sqlmodel import Session

from repository.autor import AutorRepository
from repository.database import get_session
from repository.libros import LibroRepository
from repository.prestamo import PrestamoRepository
from repository.socio import SocioRepository
from services.autor_service import AutorService
from services.libro_service import LibroService
from services.prestamo_service import PrestamoService
from services.socio_service import SocioService

SessionDep = Annotated[Session, Depends(get_session)]


def get_autor_repository(session: SessionDep) -> AutorRepository:
    return AutorRepository(session)


def get_libro_repository(session: SessionDep) -> LibroRepository:
    return LibroRepository(session)


def get_prestamo_repository(session: SessionDep) -> PrestamoRepository:
    return PrestamoRepository(session)


def get_socio_repository(session: SessionDep) -> SocioRepository:
    return SocioRepository(session)


def get_autor_service(repo: Annotated[AutorRepository, Depends(get_autor_repository)]) -> AutorService:
    return AutorService(repo)


def get_libro_service(repo: Annotated[LibroRepository, Depends(get_libro_repository)]) -> LibroService:
    return LibroService(repo)


def get_socio_service(repo: Annotated[SocioRepository, Depends(get_socio_repository)]) -> SocioService:
    return SocioService(repo)


def get_prestamo_service(
    repo: Annotated[PrestamoRepository, Depends(get_prestamo_repository)],
    libro_repo: Annotated[LibroRepository, Depends(get_libro_repository)],
    socio_repo: Annotated[SocioRepository, Depends(get_socio_repository)],
) -> PrestamoService:
    return PrestamoService(repo, libro_repo, socio_repo)


AutorServiceDep = Annotated[AutorService, Depends(get_autor_service)]
LibroServiceDep = Annotated[LibroService, Depends(get_libro_service)]
SocioServiceDep = Annotated[SocioService, Depends(get_socio_service)]
PrestamoServiceDep = Annotated[PrestamoService, Depends(get_prestamo_service)]
