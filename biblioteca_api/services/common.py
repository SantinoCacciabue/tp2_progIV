from typing import TypeVar

from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, SQLModel

from biblioteca_api.repositories.base import Repository
from biblioteca_api.services.errors import ConflictError, NotFoundError

ModelT = TypeVar("ModelT", bound=SQLModel)


def requerir_entidad(
    repository: Repository[ModelT], entity_id: int, nombre: str
) -> ModelT:
    entity = repository.get_by_id(entity_id)
    if entity is None:
        raise NotFoundError(f"{nombre} no encontrado")
    return entity


def confirmar_transaccion(
    session: Session,
    detail: str = "Conflicto de integridad: el dato ya existe o está siendo utilizado",
) -> None:
    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise ConflictError(detail) from error


def guardar(
    session: Session,
    repository: Repository[ModelT],
    entity: ModelT,
    detail: str = "Conflicto de integridad: el dato ya existe o está siendo utilizado",
) -> ModelT:
    repository.add(entity)
    confirmar_transaccion(session, detail)
    session.refresh(entity)
    return entity
