from datetime import date

from sqlalchemy import func
from sqlmodel import Session, select

from models.biblioteca import Libro, Prestamo
from repository.base import Repository


class PrestamoRepository(Repository[Prestamo]):
    def __init__(self, session: Session) -> None:
        super().__init__(session, Prestamo)

    def count_activos_by_socio(self, socio_id: int) -> int:
        return self.session.exec(
            select(func.count(Prestamo.id)).where(
                Prestamo.socio_id == socio_id,
                Prestamo.fecha_devolucion.is_(None),
            )
        ).one()

    def fetch_by_socio(self, socio_id: int, activos: bool = False) -> list[Prestamo]:
        consulta = select(Prestamo).where(Prestamo.socio_id == socio_id)
        if activos:
            consulta = consulta.where(Prestamo.fecha_devolucion.is_(None))
        return list(self.session.exec(consulta).all())

    def registrar_prestamo(self, prestamo: Prestamo, libro: Libro) -> Prestamo:
        libro.stock -= 1
        self.session.add(prestamo)
        self.session.add(libro)
        self._commit()
        self.session.refresh(prestamo)
        return prestamo

    def registrar_devolucion(
        self, prestamo: Prestamo, libro: Libro, fecha: date, multa
    ) -> Prestamo:
        prestamo.fecha_devolucion = fecha
        prestamo.multa = multa
        libro.stock += 1
        self.session.add(prestamo)
        self.session.add(libro)
        self._commit()
        self.session.refresh(prestamo)
        return prestamo
