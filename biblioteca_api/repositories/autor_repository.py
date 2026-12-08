from sqlmodel import Session

from biblioteca_api.models import Autor
from biblioteca_api.repositories.base import Repository


class AutorRepository(Repository[Autor]):
    def __init__(self, session: Session) -> None:
        super().__init__(session, Autor)
