from fastapi import APIRouter, Depends, Response, status
from sqlmodel import Session, select

from biblioteca_api.database import get_session
from biblioteca_api.models import Autor
from biblioteca_api.schemas.autor import AutorCreate, AutorRead, AutorUpdate
from biblioteca_api.routers.utils import guardar_con_conflicto, obtener_o_404

router = APIRouter(prefix="/autores", tags=["Autores"])


@router.get("", response_model=list[AutorRead])
def listar_autores(session: Session = Depends(get_session)) -> list[Autor]:
    return list(session.exec(select(Autor)).all())


@router.get("/{autor_id}", response_model=AutorRead)
def obtener_autor(autor_id: int, session: Session = Depends(get_session)) -> Autor:
    return obtener_o_404(session, Autor, autor_id)


@router.post("", response_model=AutorRead, status_code=status.HTTP_201_CREATED)
def crear_autor(datos: AutorCreate, session: Session = Depends(get_session)) -> Autor:
    autor = Autor.model_validate(datos)
    guardar_con_conflicto(session, autor)
    session.refresh(autor)
    return autor


@router.put("/{autor_id}", response_model=AutorRead)
def actualizar_autor(
    autor_id: int, datos: AutorUpdate, session: Session = Depends(get_session)
) -> Autor:
    autor = obtener_o_404(session, Autor, autor_id)
    autor.sqlmodel_update(datos.model_dump())
    guardar_con_conflicto(session, autor)
    session.refresh(autor)
    return autor


@router.delete("/{autor_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_autor(autor_id: int, session: Session = Depends(get_session)) -> Response:
    autor = obtener_o_404(session, Autor, autor_id)
    session.delete(autor)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
