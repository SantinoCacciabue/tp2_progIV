from datetime import date
from decimal import Decimal

from pydantic import ConfigDict
from sqlmodel import SQLModel


class PrestamoCreate(SQLModel):
    socio_id: int
    libro_id: int
    fecha_prestamo: date | None = None


class PrestamoRead(SQLModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    socio_id: int
    libro_id: int
    fecha_prestamo: date
    fecha_vencimiento: date
    fecha_devolucion: date | None
    multa: Decimal
