from pydantic import ConfigDict, Field
from sqlmodel import SQLModel


class AutorCreate(SQLModel):
    nombre: str = Field(min_length=1)
    nacionalidad: str | None = None


class AutorUpdate(SQLModel):
    nombre: str = Field(min_length=1)
    nacionalidad: str | None = None


class AutorRead(SQLModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    nacionalidad: str | None
