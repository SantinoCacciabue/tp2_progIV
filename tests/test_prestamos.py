from datetime import date, timedelta
from decimal import Decimal


def crear_prestamo(client, socio_id, libro_id, fecha=None):
    datos = {"socio_id": socio_id, "libro_id": libro_id}
    if fecha is not None:
        datos["fecha_prestamo"] = fecha.isoformat()
    return client.post("/prestamos", json=datos)


def test_prestamo_plazo_stock_y_listados(client, crear_socio, crear_libro):
    socio = crear_socio()
    libro = crear_libro(stock=1)
    fecha = date(2025, 1, 1)

    respuesta = crear_prestamo(client, socio["id"], libro["id"], fecha)
    assert respuesta.status_code == 201
    prestamo = respuesta.json()
    assert prestamo["fecha_vencimiento"] == "2025-01-15"
    assert client.get("/prestamos").json() == [prestamo]
    assert client.get(f"/prestamos/{prestamo['id']}").json() == prestamo
    assert client.get(f"/socios/{socio['id']}/prestamos?activos=true").json() == [prestamo]
    assert client.get(f"/socios/{socio['id']}/prestamos?activos=false").json() == [prestamo]
    assert client.get(f"/socios/{socio['id']}/prestamos").json() == [prestamo]
    assert client.get(f"/libros/{libro['id']}").json()["stock"] == 0

    sin_stock = crear_prestamo(client, socio["id"], libro["id"])
    assert sin_stock.status_code == 409
    assert client.get("/prestamos/999").status_code == 404
    assert client.get("/socios/999/prestamos").status_code == 404


def test_limite_de_prestamos_activos(client, crear_socio, crear_libro):
    socio = crear_socio()
    libros = [
        crear_libro(f"Libro {indice}", f"978-000-00000-{indice}", stock=1)
        for indice in range(1, 5)
    ]

    for libro in libros[:3]:
        assert crear_prestamo(client, socio["id"], libro["id"]).status_code == 201
    conflicto = crear_prestamo(client, socio["id"], libros[3]["id"])
    assert conflicto.status_code == 409
    assert "3 préstamos activos" in conflicto.json()["detail"]


def test_socio_inactivo_y_recursos_inexistentes(client, crear_socio, crear_libro):
    socio = crear_socio(activo=False)
    libro = crear_libro(stock=1)
    assert crear_prestamo(client, socio["id"], libro["id"]).status_code == 403
    assert crear_prestamo(client, 999, libro["id"]).status_code == 404
    assert crear_prestamo(client, socio["id"], 999).status_code == 404
    assert client.post("/prestamos", json={"socio_id": socio["id"]}).status_code == 422


def test_devolucion_multa_stock_y_duplicada(client, crear_socio, crear_libro):
    socio = crear_socio()
    libro = crear_libro(stock=1)
    fecha_prestamo = date(2025, 1, 1)
    prestamo = crear_prestamo(client, socio["id"], libro["id"], fecha_prestamo).json()
    id_prestamo = prestamo["id"]

    devolucion = client.post(
        f"/prestamos/{id_prestamo}/devolucion",
        params={"fecha_devolucion": "2025-01-18"},
    )
    assert devolucion.status_code == 200
    assert devolucion.json()["fecha_devolucion"] == "2025-01-18"
    assert Decimal(devolucion.json()["multa"]) == Decimal("300.00")
    assert client.get(f"/libros/{libro['id']}").json()["stock"] == 1
    assert client.get(f"/socios/{socio['id']}/prestamos?activos=true").json() == []
    assert len(client.get(f"/socios/{socio['id']}/prestamos").json()) == 1
    assert client.post(f"/prestamos/{id_prestamo}/devolucion").status_code == 409


def test_devolucion_a_tiempo_y_prestamo_inexistente(client, crear_socio, crear_libro):
    socio = crear_socio()
    libro = crear_libro(stock=1)
    prestamo = crear_prestamo(
        client, socio["id"], libro["id"], date.today() - timedelta(days=14)
    ).json()
    devolucion = client.post(
        f"/prestamos/{prestamo['id']}/devolucion",
        params={"fecha_devolucion": date.today().isoformat()},
    )
    assert devolucion.status_code == 200
    assert Decimal(devolucion.json()["multa"]) == Decimal("0.00")
    assert client.post("/prestamos/999/devolucion").status_code == 404
    assert client.post(
        f"/prestamos/{prestamo['id']}/devolucion?fecha_devolucion=no-es-fecha"
    ).status_code == 422
