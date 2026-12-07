from sqlmodel import Field, Relationship, SQLModel


class Socio(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nombre: str = Field(min_length=1, index=True)
    email: str = Field(min_length=1, unique=True, index=True)
    activo: bool = True

    prestamos: list["Prestamo"] = Relationship(back_populates="socio")
