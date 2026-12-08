from sqlmodel import Session, select

from biblioteca_api.models import Libro, LibroAutor
from biblioteca_api.repositories.base import Repository


class LibroRepository(Repository[Libro]):
    def __init__(self, session: Session) -> None:
        super().__init__(session, Libro)

    def listar(self, disponibles: bool = False) -> list[Libro]:
        consulta = select(Libro)
        if disponibles:
            consulta = consulta.where(Libro.stock > 0)
        return list(self.session.exec(consulta).all())

    def obtener_asociacion_autor(
        self, libro_id: int, autor_id: int
    ) -> LibroAutor | None:
        return self.session.get(LibroAutor, (libro_id, autor_id))

    def asociar_autor(self, libro_id: int, autor_id: int) -> None:
        self.session.add(LibroAutor(libro_id=libro_id, autor_id=autor_id))
