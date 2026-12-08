from fastapi import APIRouter, Depends, Response, status
from sqlmodel import Session

from biblioteca_api.database import get_session
from biblioteca_api.models import Libro
from biblioteca_api.schemas.libro import LibroCreate, LibroRead, LibroUpdate
from biblioteca_api.services import libro_service

router = APIRouter(prefix="/libros", tags=["Libros"])


@router.get("", response_model=list[LibroRead])
def listar_libros(
    disponibles: bool = False, session: Session = Depends(get_session)
) -> list[Libro]:
    return libro_service.listar_libros(session, disponibles)


@router.get("/{libro_id}", response_model=LibroRead)
def obtener_libro(libro_id: int, session: Session = Depends(get_session)) -> Libro:
    return libro_service.obtener_libro(session, libro_id)


@router.post("", response_model=LibroRead, status_code=status.HTTP_201_CREATED)
def crear_libro(datos: LibroCreate, session: Session = Depends(get_session)) -> Libro:
    return libro_service.crear_libro(session, datos)


@router.put("/{libro_id}", response_model=LibroRead)
def actualizar_libro(
    libro_id: int, datos: LibroUpdate, session: Session = Depends(get_session)
) -> Libro:
    return libro_service.actualizar_libro(session, libro_id, datos)


@router.delete("/{libro_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_libro(libro_id: int, session: Session = Depends(get_session)) -> Response:
    libro_service.eliminar_libro(session, libro_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/{libro_id}/autores/{autor_id}", response_model=LibroRead)
def asociar_autor(
    libro_id: int, autor_id: int, session: Session = Depends(get_session)
) -> Libro:
    return libro_service.asociar_autor(session, libro_id, autor_id)
