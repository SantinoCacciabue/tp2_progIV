from sqlmodel import Session, select

from models.biblioteca import Socio
from repository.base import Repository


class SocioRepository(Repository[Socio]):
    def __init__(self, session: Session) -> None:
        super().__init__(session, Socio)

    def get_by_email(self, email: str) -> Socio | None:
        return self.session.exec(select(Socio).where(Socio.email == email)).first()
