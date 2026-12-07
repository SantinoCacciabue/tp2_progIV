from pydantic import ConfigDict, Field as PydanticField
from sqlmodel import SQLModel

from biblioteca_api.schemas.autor import AutorRead


class LibroCreate(SQLModel):
    titulo: str = PydanticField(min_length=1)
    isbn: str = PydanticField(min_length=1)
    stock: int = PydanticField(default=0, ge=0)
    anio: int | None = None


class LibroUpdate(SQLModel):
    titulo: str = PydanticField(min_length=1)
    isbn: str = PydanticField(min_length=1)
    stock: int = PydanticField(ge=0)
    anio: int | None = None


class LibroRead(SQLModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    isbn: str
    stock: int
    anio: int | None
    autores: list[AutorRead] = PydanticField(default_factory=list)
