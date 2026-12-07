from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, SQLModel
from typing import TypeVar

Modelo = TypeVar("Modelo", bound=SQLModel)


def obtener_o_404(session: Session, modelo: type[Modelo], recurso_id: int) -> Modelo:
    recurso = session.get(modelo, recurso_id)
    if recurso is None:
        nombre = modelo.__name__.lower()
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{nombre.capitalize()} no encontrado",
        )
    return recurso


def guardar_con_conflicto(session: Session, recurso: SQLModel) -> None:
    try:
        session.add(recurso)
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Conflicto de integridad: el dato ya existe o está siendo utilizado",
        ) from error
