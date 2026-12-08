from datetime import date, timedelta
from decimal import Decimal

from models.biblioteca import Libro, Prestamo
from repository.libros import LibroRepository
from repository.prestamo import PrestamoRepository
from repository.socio import SocioRepository
from services.exceptions import (
    LibroNoEncontradoError,
    LibroSinStockError,
    MaxPrestamosActivosError,
    PrestamoNoEncontradoError,
    PrestamoYaDevueltoError,
    SocioInactivoError,
    SocioNoEncontradoError,
)

DIAS_PRESTAMO = 14
MULTA_POR_DIA = Decimal("100.00")
MAX_PRESTAMOS_ACTIVOS = 3


class PrestamoService:
    def __init__(
        self,
        repo: PrestamoRepository,
        libro_repo: LibroRepository,
        socio_repo: SocioRepository,
    ) -> None:
        self.repo = repo
        self.libro_repo = libro_repo
        self.socio_repo = socio_repo

    def get_prestamos(self) -> list[Prestamo]:
        return self.repo.fetch_all()

    def get_prestamos_socio(
        self, socio_id: int, activos: bool = False
    ) -> list[Prestamo]:
        if self.socio_repo.get_by_id(socio_id) is None:
            raise SocioNoEncontradoError()
        return self.repo.fetch_by_socio(socio_id, activos)

    def get_prestamo_by_id(self, prestamo_id: int) -> Prestamo:
        prestamo = self.repo.get_by_id(prestamo_id)
        if prestamo is None:
            raise PrestamoNoEncontradoError()
        return prestamo

    def prestar_libro(
        self, socio_id: int, libro_id: int, fecha_prestamo: date | None = None
    ) -> Prestamo:
        socio = self.socio_repo.get_by_id(socio_id)
        if socio is None:
            raise SocioNoEncontradoError()

        libro = self.libro_repo.get_by_id(libro_id)
        if libro is None:
            raise LibroNoEncontradoError()
        if not socio.activo:
            raise SocioInactivoError()
        if self.repo.count_activos_by_socio(socio_id) >= MAX_PRESTAMOS_ACTIVOS:
            raise MaxPrestamosActivosError()

        if libro.stock <= 0:
            raise LibroSinStockError()

        fecha = fecha_prestamo or date.today()
        prestamo = Prestamo(
            socio_id=socio_id,
            libro_id=libro_id,
            fecha_prestamo=fecha,
            fecha_vencimiento=fecha + timedelta(days=DIAS_PRESTAMO),
        )
        return self.repo.registrar_prestamo(prestamo, libro)

    def devolver_libro(
        self, prestamo_id: int, fecha_devolucion: date | None = None
    ) -> Prestamo:
        prestamo = self.get_prestamo_by_id(prestamo_id)
        if prestamo.fecha_devolucion is not None:
            raise PrestamoYaDevueltoError()

        libro: Libro | None = self.libro_repo.get_by_id(prestamo.libro_id)
        if libro is None:
            raise LibroNoEncontradoError()

        fecha = fecha_devolucion or date.today()
        dias_atraso = max(0, (fecha - prestamo.fecha_vencimiento).days)
        multa = Decimal(dias_atraso) * MULTA_POR_DIA
        return self.repo.registrar_devolucion(prestamo, libro, fecha, multa)
