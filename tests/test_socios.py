def test_crud_socios(client, crear_socio):
    socio = crear_socio()
    assert client.get("/socios").json() == [socio]
    assert client.get(f"/socios/{socio['id']}").json() == socio

    actualizado = client.put(
        f"/socios/{socio['id']}",
        json={"nombre": "Ana Gómez", "email": "ana.gomez@example.com", "activo": False},
    )
    assert actualizado.status_code == 200
    assert actualizado.json()["activo"] is False
    assert client.delete(f"/socios/{socio['id']}").status_code == 204
    assert client.get(f"/socios/{socio['id']}").status_code == 404


def test_email_unico_validacion_y_socios_inexistentes(client, crear_socio):
    socio = crear_socio()
    duplicado = client.post(
        "/socios",
        json={"nombre": "Otra", "email": socio["email"], "activo": True},
    )
    assert duplicado.status_code == 409
    assert client.post(
        "/socios", json={"nombre": "Inválido", "email": "no-es-email"}
    ).status_code == 422
    assert client.get("/socios/999").status_code == 404
    assert client.put(
        "/socios/999",
        json={"nombre": "Nadie", "email": "nadie@example.com", "activo": True},
    ).status_code == 404
    assert client.delete("/socios/999").status_code == 404


def test_email_duplicado_al_actualizar_y_no_borrar_socio_prestado(client, crear_socio, crear_libro):
    socio = crear_socio()
    otro_socio = crear_socio("Luis", "luis@example.com")
    libro = crear_libro(stock=1)
    assert client.post(
        "/prestamos", json={"socio_id": socio["id"], "libro_id": libro["id"]}
    ).status_code == 201

    duplicado = client.put(
        f"/socios/{otro_socio['id']}",
        json={
            "nombre": otro_socio["nombre"],
            "email": socio["email"],
            "activo": otro_socio["activo"],
        },
    )
    assert duplicado.status_code == 409
    assert client.delete(f"/socios/{socio['id']}").status_code == 409
