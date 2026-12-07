from sqlmodel import Field, Relationship, SQLModel


class LibroAutor(SQLModel, table=True):
    libro_id: int = Field(foreign_key="libro.id", primary_key=True, ondelete="CASCADE")
    autor_id: int = Field(foreign_key="autor.id", primary_key=True, ondelete="CASCADE")


class Libro(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    titulo: str = Field(min_length=1, index=True)
    isbn: str = Field(min_length=1, unique=True, index=True)
    stock: int = Field(default=0, ge=0)
    anio: int | None = None

    autores: list["Autor"] = Relationship(back_populates="libros", link_model=LibroAutor)
    prestamos: list["Prestamo"] = Relationship(back_populates="libro")
