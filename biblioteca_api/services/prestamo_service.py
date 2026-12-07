from datetime import date, timedelta
from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy import func
from sqlmodel import Session, select

from biblioteca_api.models import Libro, Prestamo, Socio
from biblioteca_api.schemas.prestamo import PrestamoCreate

LIMITE_PRESTAMOS_ACTIVOS = 3
PLAZO_PRESTAMO_DIAS = 14
MULTA_DIARIA = Decimal("100.00")


def crear_prestamo(session: Session, datos: PrestamoCreate) -> Prestamo:
    socio = session.get(Socio, datos.socio_id)
    if socio is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Socio no encontrado")

    libro = session.get(Libro, datos.libro_id)
    if libro is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Libro no encontrado")
    if not socio.activo:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="El socio está inactivo")

    prestamos_activos = session.exec(
        select(func.count(Prestamo.id)).where(
            Prestamo.socio_id == datos.socio_id,
            Prestamo.fecha_devolucion.is_(None),
        )
    ).one()
    if prestamos_activos >= LIMITE_PRESTAMOS_ACTIVOS:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"El socio no puede tener más de {LIMITE_PRESTAMOS_ACTIVOS} préstamos activos",
        )
    if libro.stock <= 0:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="No hay stock disponible")

    fecha_prestamo = datos.fecha_prestamo or date.today()
    prestamo = Prestamo(
        socio_id=datos.socio_id,
        libro_id=datos.libro_id,
        fecha_prestamo=fecha_prestamo,
        fecha_vencimiento=fecha_prestamo + timedelta(days=PLAZO_PRESTAMO_DIAS),
    )
    libro.stock -= 1
    session.add(prestamo)
    session.add(libro)
    session.commit()
    session.refresh(prestamo)
    return prestamo


def registrar_devolucion(
    session: Session, prestamo: Prestamo, fecha_devolucion: date | None = None
) -> Prestamo:
    if prestamo.fecha_devolucion is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="El préstamo ya fue devuelto")

    libro = session.get(Libro, prestamo.libro_id)
    if libro is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Libro no encontrado")

    fecha = fecha_devolucion or date.today()
    dias_atraso = (fecha - prestamo.fecha_vencimiento).days
    prestamo.fecha_devolucion = fecha
    prestamo.multa = Decimal(max(0, dias_atraso)) * MULTA_DIARIA
    libro.stock += 1
    session.add(prestamo)
    session.add(libro)
    session.commit()
    session.refresh(prestamo)
    return prestamo
