from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlmodel import Session, select

from biblioteca_api.database import get_session
from biblioteca_api.models import Prestamo
from biblioteca_api.routers.utils import obtener_o_404
from biblioteca_api.schemas.prestamo import PrestamoCreate, PrestamoRead
from biblioteca_api.services.prestamo_service import crear_prestamo, registrar_devolucion

router = APIRouter(prefix="/prestamos", tags=["Préstamos"])


@router.post("", response_model=PrestamoRead, status_code=201)
def crear(datos: PrestamoCreate, session: Session = Depends(get_session)) -> Prestamo:
    return crear_prestamo(session, datos)


@router.get("", response_model=list[PrestamoRead])
def listar(session: Session = Depends(get_session)) -> list[Prestamo]:
    return list(session.exec(select(Prestamo)).all())


@router.get("/{prestamo_id}", response_model=PrestamoRead)
def obtener(prestamo_id: int, session: Session = Depends(get_session)) -> Prestamo:
    return obtener_o_404(session, Prestamo, prestamo_id)


@router.post("/{prestamo_id}/devolucion", response_model=PrestamoRead)
def devolver(
    prestamo_id: int,
    fecha_devolucion: date | None = Query(default=None),
    session: Session = Depends(get_session),
) -> Prestamo:
    prestamo = obtener_o_404(session, Prestamo, prestamo_id)
    return registrar_devolucion(session, prestamo, fecha_devolucion)
