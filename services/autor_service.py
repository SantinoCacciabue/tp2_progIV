from sqlalchemy.exc import IntegrityError

from models.biblioteca import Autor, AutorBase
from repository.autor import AutorRepository
from services.exceptions import AutorAsociadoError, AutorNoEncontradoError


class AutorService:
    def __init__(self, repo: AutorRepository) -> None:
        self.repo = repo

    def get_autores(self) -> list[Autor]:
        return self.repo.fetch_all()

    def get_autor_by_id(self, autor_id: int) -> Autor:
        autor = self.repo.get_by_id(autor_id)
        if autor is None:
            raise AutorNoEncontradoError()
        return autor

    def create_autor(self, datos: AutorBase) -> Autor:
        return self.repo.save(Autor.model_validate(datos))

    def update_autor(self, autor_id: int, datos: AutorBase) -> Autor:
        autor = self.get_autor_by_id(autor_id)
        autor.sqlmodel_update(datos.model_dump())
        return self.repo.save(autor)

    def delete_autor(self, autor_id: int) -> None:
        autor = self.get_autor_by_id(autor_id)
        try:
            self.repo.delete(autor)
        except IntegrityError as error:
            raise AutorAsociadoError() from error
