from sqlmodel import Session

from models.biblioteca import Autor
from repository.base import Repository


class AutorRepository(Repository[Autor]):
    def __init__(self, session: Session) -> None:
        super().__init__(session, Autor)
