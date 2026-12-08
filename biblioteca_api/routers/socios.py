from fastapi import APIRouter, Depends, Response, status
from sqlmodel import Session

from biblioteca_api.database import get_session
from biblioteca_api.models import Socio
from biblioteca_api.schemas.socio import SocioCreate, SocioRead, SocioUpdate
from biblioteca_api.services import socio_service

router = APIRouter(prefix="/socios", tags=["Socios"])


@router.get("", response_model=list[SocioRead])
def listar_socios(session: Session = Depends(get_session)) -> list[Socio]:
    return socio_service.listar_socios(session)


@router.get("/{socio_id}", response_model=SocioRead)
def obtener_socio(socio_id: int, session: Session = Depends(get_session)) -> Socio:
    return socio_service.obtener_socio(session, socio_id)


@router.post("", response_model=SocioRead, status_code=status.HTTP_201_CREATED)
def crear_socio(datos: SocioCreate, session: Session = Depends(get_session)) -> Socio:
    return socio_service.crear_socio(session, datos)


@router.put("/{socio_id}", response_model=SocioRead)
def actualizar_socio(
    socio_id: int, datos: SocioUpdate, session: Session = Depends(get_session)
) -> Socio:
    return socio_service.actualizar_socio(session, socio_id, datos)


@router.delete("/{socio_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_socio(socio_id: int, session: Session = Depends(get_session)) -> Response:
    socio_service.eliminar_socio(session, socio_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
