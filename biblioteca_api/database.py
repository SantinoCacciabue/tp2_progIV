import os
from collections.abc import Generator

from sqlalchemy import event
from sqlalchemy.engine import Engine
from sqlmodel import Session, SQLModel, create_engine

DATABASE_URL = os.getenv("BIBLIOTECA_DATABASE_URL", "sqlite:///./biblioteca.db")


def crear_motor(database_url: str, **opciones) -> Engine:
    connect_args = {"check_same_thread": False} if database_url.startswith("sqlite") else {}
    motor = create_engine(database_url, connect_args=connect_args, **opciones)
    if database_url.startswith("sqlite"):
        @event.listens_for(motor, "connect")
        def habilitar_claves_foraneas(connection, _record) -> None:
            cursor = connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.close()

    return motor


engine = crear_motor(DATABASE_URL)


def create_db_and_tables() -> None:
    from biblioteca_api import models  # noqa: F401

    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
