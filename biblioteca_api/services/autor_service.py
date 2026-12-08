from sqlmodel import Session

from biblioteca_api.models import Autor
from biblioteca_api.repositories import AutorRepository
from biblioteca_api.schemas.autor import AutorCreate, AutorUpdate
from biblioteca_api.services.common import confirmar_transaccion, guardar, requerir_entidad


def listar_autores(session: Session) -> list[Autor]:
    return AutorRepository(session).list_all()


def obtener_autor(session: Session, autor_id: int) -> Autor:
    return requerir_entidad(AutorRepository(session), autor_id, "Autor")


def crear_autor(session: Session, datos: AutorCreate) -> Autor:
    autor = Autor.model_validate(datos)
    return guardar(session, AutorRepository(session), autor)


def actualizar_autor(session: Session, autor_id: int, datos: AutorUpdate) -> Autor:
    repository = AutorRepository(session)
    autor = requerir_entidad(repository, autor_id, "Autor")
    autor.sqlmodel_update(datos.model_dump())
    confirmar_transaccion(session)
    session.refresh(autor)
    return autor


def eliminar_autor(session: Session, autor_id: int) -> None:
    repository = AutorRepository(session)
    autor = requerir_entidad(repository, autor_id, "Autor")
    repository.delete(autor)
    confirmar_transaccion(session, "No se puede eliminar un autor asociado a libros")
