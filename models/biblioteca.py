from datetime import date
from decimal import Decimal

from sqlmodel import Field, Relationship, SQLModel


class LibroAutor(SQLModel, table=True):
    libro_id: int = Field(foreign_key="libro.id", primary_key=True, ondelete="CASCADE")
    autor_id: int = Field(foreign_key="autor.id", primary_key=True, ondelete="CASCADE")


class AutorBase(SQLModel):
    nombre: str = Field(min_length=1, index=True)
    nacionalidad: str | None = None


class Autor(AutorBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    libros: list["Libro"] = Relationship(back_populates="autores", link_model=LibroAutor)


class LibroBase(SQLModel):
    titulo: str = Field(min_length=1, index=True)
    isbn: str = Field(min_length=1, unique=True, index=True)
    stock: int = Field(default=0, ge=0)
    anio: int | None = None


class Libro(LibroBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    autores: list[Autor] = Relationship(back_populates="libros", link_model=LibroAutor)
    prestamos: list["Prestamo"] = Relationship(back_populates="libro")


class SocioBase(SQLModel):
    nombre: str = Field(min_length=1, index=True)
    email: str = Field(min_length=1, unique=True, index=True)
    activo: bool = True


class Socio(SocioBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    prestamos: list["Prestamo"] = Relationship(back_populates="socio")


class PrestamoBase(SQLModel):
    socio_id: int = Field(foreign_key="socio.id", index=True)
    libro_id: int = Field(foreign_key="libro.id", index=True)
    fecha_prestamo: date
    fecha_vencimiento: date
    fecha_devolucion: date | None = None
    multa: Decimal = Field(default=Decimal("0"), max_digits=10, decimal_places=2)


class Prestamo(PrestamoBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    socio: Socio = Relationship(back_populates="prestamos")
    libro: Libro = Relationship(back_populates="prestamos")
