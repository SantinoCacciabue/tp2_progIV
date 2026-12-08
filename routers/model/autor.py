from pydantic import ConfigDict
from sqlmodel import SQLModel

from models.biblioteca import AutorBase


class AutorRequest(AutorBase):
    pass


class AutorResponse(AutorBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
