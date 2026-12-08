from datetime import date

from fastapi import APIRouter, Depends, Query, status
from sqlmodel import Session

from biblioteca_api.database import get_session
from biblioteca_api.models import Prestamo
from biblioteca_api.schemas.prestamo import PrestamoCreate, PrestamoRead
from biblioteca_api.services import prestamo_service

router = APIRouter(prefix="/prestamos", tags=["Préstamos"])


@router.post("", response_model=PrestamoRead, status_code=status.HTTP_201_CREATED)
def crear(datos: PrestamoCreate, session: Session = Depends(get_session)) -> Prestamo:
    return prestamo_service.crear_prestamo(session, datos)


@router.get("", response_model=list[PrestamoRead])
def listar(session: Session = Depends(get_session)) -> list[Prestamo]:
    return prestamo_service.listar_prestamos(session)


@router.get("/{prestamo_id}", response_model=PrestamoRead)
def obtener(prestamo_id: int, session: Session = Depends(get_session)) -> Prestamo:
    return prestamo_service.obtener_prestamo(session, prestamo_id)


@router.post("/{prestamo_id}/devolucion", response_model=PrestamoRead)
def devolver(
    prestamo_id: int,
    fecha_devolucion: date | None = Query(default=None),
    session: Session = Depends(get_session),
) -> Prestamo:
    return prestamo_service.registrar_devolucion(
        session, prestamo_id, fecha_devolucion
    )
