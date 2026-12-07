from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from biblioteca_api.database import get_session
from biblioteca_api.models import Autor, Libro, LibroAutor
from biblioteca_api.routers.utils import guardar_con_conflicto, obtener_o_404
from biblioteca_api.schemas.libro import LibroCreate, LibroRead, LibroUpdate

router = APIRouter(prefix="/libros", tags=["Libros"])


@router.get("", response_model=list[LibroRead])
def listar_libros(
    disponibles: bool = False, session: Session = Depends(get_session)
) -> list[Libro]:
    consulta = select(Libro)
    if disponibles:
        consulta = consulta.where(Libro.stock > 0)
    return list(session.exec(consulta).all())


@router.get("/{libro_id}", response_model=LibroRead)
def obtener_libro(libro_id: int, session: Session = Depends(get_session)) -> Libro:
    return obtener_o_404(session, Libro, libro_id)


@router.post("", response_model=LibroRead, status_code=status.HTTP_201_CREATED)
def crear_libro(datos: LibroCreate, session: Session = Depends(get_session)) -> Libro:
    libro = Libro.model_validate(datos)
    guardar_con_conflicto(session, libro)
    session.refresh(libro)
    return libro


@router.put("/{libro_id}", response_model=LibroRead)
def actualizar_libro(
    libro_id: int, datos: LibroUpdate, session: Session = Depends(get_session)
) -> Libro:
    libro = obtener_o_404(session, Libro, libro_id)
    libro.sqlmodel_update(datos.model_dump())
    guardar_con_conflicto(session, libro)
    session.refresh(libro)
    return libro


@router.delete("/{libro_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_libro(libro_id: int, session: Session = Depends(get_session)) -> Response:
    libro = obtener_o_404(session, Libro, libro_id)
    session.delete(libro)
    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No se puede eliminar un libro asociado a préstamos",
        ) from error
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/{libro_id}/autores/{autor_id}", response_model=LibroRead)
def asociar_autor(
    libro_id: int, autor_id: int, session: Session = Depends(get_session)
) -> Libro:
    libro = obtener_o_404(session, Libro, libro_id)
    obtener_o_404(session, Autor, autor_id)
    asociacion = session.get(LibroAutor, (libro_id, autor_id))
    if asociacion is None:
        session.add(LibroAutor(libro_id=libro_id, autor_id=autor_id))
        session.commit()
    session.refresh(libro)
    return libro
