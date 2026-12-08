from sqlmodel import Session, select

from models.biblioteca import Autor, Libro, LibroAutor
from repository.base import Repository


class LibroRepository(Repository[Libro]):
    def __init__(self, session: Session) -> None:
        super().__init__(session, Libro)

    def fetch_disponibles(self) -> list[Libro]:
        return list(
            self.session.exec(select(Libro).where(Libro.stock > 0)).all()
        )

    def get_by_isbn(self, isbn: str) -> Libro | None:
        return self.session.exec(select(Libro).where(Libro.isbn == isbn)).first()

    def get_autor(self, autor_id: int) -> Autor | None:
        return self.session.get(Autor, autor_id)

    def add_autor(self, libro: Libro, autor: Autor) -> Libro:
        if autor not in libro.autores:
            libro.autores.append(autor)
            self.session.add(libro)
            self._commit()
            self.session.refresh(libro)
        return libro
