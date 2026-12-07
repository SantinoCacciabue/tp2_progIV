from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from biblioteca_api.database import get_session
from biblioteca_api.models import Prestamo, Socio
from biblioteca_api.routers.utils import obtener_o_404
from biblioteca_api.schemas.prestamo import PrestamoRead

router = APIRouter(prefix="/socios", tags=["Préstamos"])


@router.get("/{socio_id}/prestamos", response_model=list[PrestamoRead])
def listar_prestamos_socio(
    socio_id: int, activos: bool = False, session: Session = Depends(get_session)
) -> list[Prestamo]:
    obtener_o_404(session, Socio, socio_id)
    consulta = select(Prestamo).where(Prestamo.socio_id == socio_id)
    if activos:
        consulta = consulta.where(Prestamo.fecha_devolucion.is_(None))
    return list(session.exec(consulta).all())
