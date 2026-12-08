from pydantic import ConfigDict, Field
from sqlmodel import SQLModel

from models.biblioteca import LibroBase
from routers.model.autor import AutorResponse


class LibroRequest(LibroBase):
    pass


class LibroUpdate(LibroBase):
    stock: int = Field(ge=0)


class LibroResponse(LibroBase):
    model_config = ConfigDict(from_attributes=True)

    id: int


class LibroConAutoresResponse(LibroResponse):
    autores: list[AutorResponse] = Field(default_factory=list)
