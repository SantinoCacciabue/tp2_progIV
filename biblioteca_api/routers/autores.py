from fastapi import APIRouter, Depends, Response, status
from sqlmodel import Session

from biblioteca_api.database import get_session
from biblioteca_api.models import Autor
from biblioteca_api.schemas.autor import AutorCreate, AutorRead, AutorUpdate
from biblioteca_api.services import autor_service

router = APIRouter(prefix="/autores", tags=["Autores"])


@router.get("", response_model=list[AutorRead])
def listar_autores(session: Session = Depends(get_session)) -> list[Autor]:
    return autor_service.listar_autores(session)


@router.get("/{autor_id}", response_model=AutorRead)
def obtener_autor(autor_id: int, session: Session = Depends(get_session)) -> Autor:
    return autor_service.obtener_autor(session, autor_id)


@router.post("", response_model=AutorRead, status_code=status.HTTP_201_CREATED)
def crear_autor(datos: AutorCreate, session: Session = Depends(get_session)) -> Autor:
    return autor_service.crear_autor(session, datos)


@router.put("/{autor_id}", response_model=AutorRead)
def actualizar_autor(
    autor_id: int, datos: AutorUpdate, session: Session = Depends(get_session)
) -> Autor:
    return autor_service.actualizar_autor(session, autor_id, datos)


@router.delete("/{autor_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_autor(autor_id: int, session: Session = Depends(get_session)) -> Response:
    autor_service.eliminar_autor(session, autor_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
