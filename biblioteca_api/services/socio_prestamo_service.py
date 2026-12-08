from sqlmodel import Session

from biblioteca_api.models import Prestamo
from biblioteca_api.repositories import PrestamoRepository, SocioRepository
from biblioteca_api.services.common import requerir_entidad


def listar_prestamos_socio(
    session: Session, socio_id: int, activos: bool = False
) -> list[Prestamo]:
    requerir_entidad(SocioRepository(session), socio_id, "Socio")
    return PrestamoRepository(session).listar_del_socio(socio_id, activos)
