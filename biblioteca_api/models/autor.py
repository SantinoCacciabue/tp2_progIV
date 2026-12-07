from sqlmodel import Field, Relationship, SQLModel

from biblioteca_api.models.libro import Libro, LibroAutor


class Autor(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nombre: str = Field(min_length=1, index=True)
    nacionalidad: str | None = None

    libros: list[Libro] = Relationship(back_populates="autores", link_model=LibroAutor)
