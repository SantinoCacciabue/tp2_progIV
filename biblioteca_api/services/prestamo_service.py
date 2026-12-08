from datetime import date, timedelta
from decimal import Decimal

from sqlmodel import Session

from biblioteca_api.models import Libro, Prestamo
from biblioteca_api.repositories import LibroRepository, PrestamoRepository, SocioRepository
from biblioteca_api.schemas.prestamo import PrestamoCreate
from biblioteca_api.services.common import confirmar_transaccion, requerir_entidad
from biblioteca_api.services.errors import ConflictError, ForbiddenError

LIMITE_PRESTAMOS_ACTIVOS = 3
PLAZO_PRESTAMO_DIAS = 14
MULTA_DIARIA = Decimal("100.00")


def crear_prestamo(session: Session, datos: PrestamoCreate) -> Prestamo:
    socios = SocioRepository(session)
    libros = LibroRepository(session)
    prestamos = PrestamoRepository(session)

    socio = requerir_entidad(socios, datos.socio_id, "Socio")
    libro = requerir_entidad(libros, datos.libro_id, "Libro")
    if not socio.activo:
        raise ForbiddenError("El socio está inactivo")

    if prestamos.contar_activos_del_socio(datos.socio_id) >= LIMITE_PRESTAMOS_ACTIVOS:
        raise ConflictError(
            f"El socio no puede tener más de {LIMITE_PRESTAMOS_ACTIVOS} préstamos activos"
        )
    if libro.stock <= 0:
        raise ConflictError("No hay stock disponible")

    fecha_prestamo = datos.fecha_prestamo or date.today()
    prestamo = Prestamo(
        socio_id=datos.socio_id,
        libro_id=datos.libro_id,
        fecha_prestamo=fecha_prestamo,
        fecha_vencimiento=fecha_prestamo + timedelta(days=PLAZO_PRESTAMO_DIAS),
    )
    libro.stock -= 1
    prestamos.add(prestamo)
    libros.add(libro)
    confirmar_transaccion(session)
    session.refresh(prestamo)
    return prestamo


def listar_prestamos(session: Session) -> list[Prestamo]:
    return PrestamoRepository(session).list_all()


def obtener_prestamo(session: Session, prestamo_id: int) -> Prestamo:
    return requerir_entidad(PrestamoRepository(session), prestamo_id, "Prestamo")


def registrar_devolucion(
    session: Session, prestamo_id: int, fecha_devolucion: date | None = None
) -> Prestamo:
    prestamos = PrestamoRepository(session)
    libros = LibroRepository(session)
    prestamo = requerir_entidad(prestamos, prestamo_id, "Prestamo")
    if prestamo.fecha_devolucion is not None:
        raise ConflictError("El préstamo ya fue devuelto")

    libro: Libro = requerir_entidad(libros, prestamo.libro_id, "Libro")
    fecha = fecha_devolucion or date.today()
    dias_atraso = (fecha - prestamo.fecha_vencimiento).days
    prestamo.fecha_devolucion = fecha
    prestamo.multa = Decimal(max(0, dias_atraso)) * MULTA_DIARIA
    libro.stock += 1
    prestamos.add(prestamo)
    libros.add(libro)
    confirmar_transaccion(session)
    session.refresh(prestamo)
    return prestamo
