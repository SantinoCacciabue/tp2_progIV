from sqlmodel import Session

from biblioteca_api.models import Libro
from biblioteca_api.repositories import AutorRepository, LibroRepository
from biblioteca_api.schemas.libro import LibroCreate, LibroUpdate
from biblioteca_api.services.common import confirmar_transaccion, guardar, requerir_entidad


def listar_libros(session: Session, disponibles: bool = False) -> list[Libro]:
    return LibroRepository(session).listar(disponibles)


def obtener_libro(session: Session, libro_id: int) -> Libro:
    return requerir_entidad(LibroRepository(session), libro_id, "Libro")


def crear_libro(session: Session, datos: LibroCreate) -> Libro:
    libro = Libro.model_validate(datos)
    return guardar(session, LibroRepository(session), libro)


def actualizar_libro(session: Session, libro_id: int, datos: LibroUpdate) -> Libro:
    repository = LibroRepository(session)
    libro = requerir_entidad(repository, libro_id, "Libro")
    libro.sqlmodel_update(datos.model_dump())
    confirmar_transaccion(session)
    session.refresh(libro)
    return libro


def eliminar_libro(session: Session, libro_id: int) -> None:
    repository = LibroRepository(session)
    libro = requerir_entidad(repository, libro_id, "Libro")
    repository.delete(libro)
    confirmar_transaccion(session, "No se puede eliminar un libro asociado a préstamos")


def asociar_autor(session: Session, libro_id: int, autor_id: int) -> Libro:
    libros = LibroRepository(session)
    libro = requerir_entidad(libros, libro_id, "Libro")
    requerir_entidad(AutorRepository(session), autor_id, "Autor")
    if libros.obtener_asociacion_autor(libro_id, autor_id) is None:
        libros.asociar_autor(libro_id, autor_id)
        confirmar_transaccion(session)
    session.refresh(libro)
    return libro
