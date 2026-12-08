from pydantic import ConfigDict, EmailStr, Field
from sqlmodel import SQLModel

from models.biblioteca import SocioBase


class SocioRequest(SocioBase):
    email: EmailStr


class SocioUpdate(SQLModel):
    nombre: str = Field(min_length=1)
    email: EmailStr
    activo: bool


class SocioResponse(SQLModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    email: EmailStr
    activo: bool
