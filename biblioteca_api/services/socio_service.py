from sqlmodel import Session

from biblioteca_api.models import Socio
from biblioteca_api.repositories import SocioRepository
from biblioteca_api.schemas.socio import SocioCreate, SocioUpdate
from biblioteca_api.services.common import confirmar_transaccion, guardar, requerir_entidad


def listar_socios(session: Session) -> list[Socio]:
    return SocioRepository(session).list_all()


def obtener_socio(session: Session, socio_id: int) -> Socio:
    return requerir_entidad(SocioRepository(session), socio_id, "Socio")


def crear_socio(session: Session, datos: SocioCreate) -> Socio:
    socio = Socio.model_validate(datos)
    return guardar(session, SocioRepository(session), socio)


def actualizar_socio(session: Session, socio_id: int, datos: SocioUpdate) -> Socio:
    repository = SocioRepository(session)
    socio = requerir_entidad(repository, socio_id, "Socio")
    socio.sqlmodel_update(datos.model_dump())
    confirmar_transaccion(session)
    session.refresh(socio)
    return socio


def eliminar_socio(session: Session, socio_id: int) -> None:
    repository = SocioRepository(session)
    socio = requerir_entidad(repository, socio_id, "Socio")
    repository.delete(socio)
    confirmar_transaccion(session, "No se puede eliminar un socio asociado a préstamos")
