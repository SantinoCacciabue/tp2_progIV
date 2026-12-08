from sqlalchemy.exc import IntegrityError

from models.biblioteca import Libro, LibroBase
from repository.libros import LibroRepository
from services.exceptions import (
    AutorNoEncontradoError,
    ConflictError,
    LibroAsociadoError,
    LibroNoEncontradoError,
)


class LibroService:
    def __init__(self, repo: LibroRepository) -> None:
        self.repo = repo

    def get_libros(self, disponibles: bool = False) -> list[Libro]:
        if disponibles:
            return self.repo.fetch_disponibles()
        return self.repo.fetch_all()

    def get_libro_by_id(self, libro_id: int) -> Libro:
        libro = self.repo.get_by_id(libro_id)
        if libro is None:
            raise LibroNoEncontradoError()
        return libro

    def create_libro(self, datos: LibroBase) -> Libro:
        self._validar_isbn_disponible(datos.isbn)
        return self.repo.save(Libro.model_validate(datos))

    def update_libro(self, libro_id: int, datos: LibroBase) -> Libro:
        libro = self.get_libro_by_id(libro_id)
        self._validar_isbn_disponible(datos.isbn, libro_id)
        libro.sqlmodel_update(datos.model_dump())
        return self.repo.save(libro)

    def delete_libro(self, libro_id: int) -> None:
        libro = self.get_libro_by_id(libro_id)
        try:
            self.repo.delete(libro)
        except IntegrityError as error:
            raise LibroAsociadoError() from error

    def agregar_autor(self, libro_id: int, autor_id: int) -> Libro:
        libro = self.get_libro_by_id(libro_id)
        autor = self.repo.get_autor(autor_id)
        if autor is None:
            raise AutorNoEncontradoError()
        return self.repo.add_autor(libro, autor)

    def _validar_isbn_disponible(self, isbn: str, libro_id: int | None = None) -> None:
        otro = self.repo.get_by_isbn(isbn)
        if otro is not None and otro.id != libro_id:
            raise ConflictError(
                "Conflicto de integridad: el dato ya existe o está siendo utilizado"
            )
