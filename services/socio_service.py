from sqlalchemy.exc import IntegrityError

from models.biblioteca import Socio, SocioBase
from repository.socio import SocioRepository
from services.exceptions import (
    ConflictError,
    SocioAsociadoError,
    SocioNoEncontradoError,
)


class SocioService:
    def __init__(self, repo: SocioRepository) -> None:
        self.repo = repo

    def get_socios(self) -> list[Socio]:
        return self.repo.fetch_all()

    def get_socio_by_id(self, socio_id: int) -> Socio:
        socio = self.repo.get_by_id(socio_id)
        if socio is None:
            raise SocioNoEncontradoError()
        return socio

    def create_socio(self, datos: SocioBase) -> Socio:
        self._validar_email_disponible(str(datos.email))
        return self.repo.save(Socio.model_validate(datos))

    def update_socio(self, socio_id: int, datos: SocioBase) -> Socio:
        socio = self.get_socio_by_id(socio_id)
        self._validar_email_disponible(str(datos.email), socio_id)
        socio.sqlmodel_update(datos.model_dump())
        return self.repo.save(socio)

    def delete_socio(self, socio_id: int) -> None:
        socio = self.get_socio_by_id(socio_id)
        try:
            self.repo.delete(socio)
        except IntegrityError as error:
            raise SocioAsociadoError() from error

    def _validar_email_disponible(self, email: str, socio_id: int | None = None) -> None:
        otro = self.repo.get_by_email(email)
        if otro is not None and otro.id != socio_id:
            raise ConflictError(
                "Conflicto de integridad: el dato ya existe o está siendo utilizado"
            )
