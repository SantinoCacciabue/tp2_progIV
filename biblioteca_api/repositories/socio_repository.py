from sqlmodel import Session

from biblioteca_api.models import Socio
from biblioteca_api.repositories.base import Repository


class SocioRepository(Repository[Socio]):
    def __init__(self, session: Session) -> None:
        super().__init__(session, Socio)
