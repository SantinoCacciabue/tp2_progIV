from fastapi import APIRouter, Depends
from sqlmodel import Session

from biblioteca_api.database import get_session
from biblioteca_api.models import Prestamo
from biblioteca_api.schemas.prestamo import PrestamoRead
from biblioteca_api.services.socio_prestamo_service import listar_prestamos_socio

router = APIRouter(prefix="/socios", tags=["Préstamos"])


@router.get("/{socio_id}/prestamos", response_model=list[PrestamoRead])
def listar(
    socio_id: int, activos: bool = False, session: Session = Depends(get_session)
) -> list[Prestamo]:
    return listar_prestamos_socio(session, socio_id, activos)
