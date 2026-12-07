from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from biblioteca_api.database import get_session
from biblioteca_api.models import Socio
from biblioteca_api.routers.utils import guardar_con_conflicto, obtener_o_404
from biblioteca_api.schemas.socio import SocioCreate, SocioRead, SocioUpdate

router = APIRouter(prefix="/socios", tags=["Socios"])


@router.get("", response_model=list[SocioRead])
def listar_socios(session: Session = Depends(get_session)) -> list[Socio]:
    return list(session.exec(select(Socio)).all())


@router.get("/{socio_id}", response_model=SocioRead)
def obtener_socio(socio_id: int, session: Session = Depends(get_session)) -> Socio:
    return obtener_o_404(session, Socio, socio_id)


@router.post("", response_model=SocioRead, status_code=status.HTTP_201_CREATED)
def crear_socio(datos: SocioCreate, session: Session = Depends(get_session)) -> Socio:
    socio = Socio.model_validate(datos)
    guardar_con_conflicto(session, socio)
    session.refresh(socio)
    return socio


@router.put("/{socio_id}", response_model=SocioRead)
def actualizar_socio(
    socio_id: int, datos: SocioUpdate, session: Session = Depends(get_session)
) -> Socio:
    socio = obtener_o_404(session, Socio, socio_id)
    socio.sqlmodel_update(datos.model_dump())
    guardar_con_conflicto(session, socio)
    session.refresh(socio)
    return socio


@router.delete("/{socio_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_socio(socio_id: int, session: Session = Depends(get_session)) -> Response:
    socio = obtener_o_404(session, Socio, socio_id)
    session.delete(socio)
    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No se puede eliminar un socio asociado a préstamos",
        ) from error
    return Response(status_code=status.HTTP_204_NO_CONTENT)
