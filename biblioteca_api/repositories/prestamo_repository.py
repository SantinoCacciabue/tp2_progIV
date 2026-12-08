from sqlalchemy import func
from sqlmodel import Session, select

from biblioteca_api.models import Prestamo
from biblioteca_api.repositories.base import Repository


class PrestamoRepository(Repository[Prestamo]):
    def __init__(self, session: Session) -> None:
        super().__init__(session, Prestamo)

    def contar_activos_del_socio(self, socio_id: int) -> int:
        return self.session.exec(
            select(func.count(Prestamo.id)).where(
                Prestamo.socio_id == socio_id,
                Prestamo.fecha_devolucion.is_(None),
            )
        ).one()

    def listar_del_socio(self, socio_id: int, activos: bool = False) -> list[Prestamo]:
        consulta = select(Prestamo).where(Prestamo.socio_id == socio_id)
        if activos:
            consulta = consulta.where(Prestamo.fecha_devolucion.is_(None))
        return list(self.session.exec(consulta).all())
