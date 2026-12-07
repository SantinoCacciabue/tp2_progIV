import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import SQLModel

from biblioteca_api import database
from biblioteca_api.main import app


@pytest.fixture
def client(monkeypatch):
    test_engine = database.crear_motor(
        "sqlite://",
        poolclass=StaticPool,
    )
    monkeypatch.setattr(database, "engine", test_engine)
    SQLModel.metadata.create_all(test_engine)
    with TestClient(app) as test_client:
        yield test_client
    SQLModel.metadata.drop_all(test_engine)
    test_engine.dispose()


@pytest.fixture
def crear_autor(client):
    def crear(nombre="Jorge Luis Borges", nacionalidad="Argentina"):
        respuesta = client.post(
            "/autores",
            json={"nombre": nombre, "nacionalidad": nacionalidad},
        )
        assert respuesta.status_code == 201
        return respuesta.json()

    return crear


@pytest.fixture
def crear_libro(client):
    def crear(titulo="Ficciones", isbn="978-950-07-0001-1", stock=2, anio=1944):
        respuesta = client.post(
            "/libros",
            json={"titulo": titulo, "isbn": isbn, "stock": stock, "anio": anio},
        )
        assert respuesta.status_code == 201
        return respuesta.json()

    return crear


@pytest.fixture
def crear_socio(client):
    def crear(nombre="Ana Pérez", email="ana@example.com", activo=True):
        respuesta = client.post(
            "/socios",
            json={"nombre": nombre, "email": email, "activo": activo},
        )
        assert respuesta.status_code == 201
        return respuesta.json()

    return crear
