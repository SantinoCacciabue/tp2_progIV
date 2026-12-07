from pydantic import ConfigDict, EmailStr, Field
from sqlmodel import SQLModel


class SocioCreate(SQLModel):
    nombre: str = Field(min_length=1)
    email: EmailStr
    activo: bool = True


class SocioUpdate(SQLModel):
    nombre: str = Field(min_length=1)
    email: EmailStr
    activo: bool


class SocioRead(SQLModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    email: EmailStr
    activo: bool
