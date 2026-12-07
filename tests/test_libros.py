def test_crud_libros_y_filtro(client, crear_libro):
    disponible = crear_libro()
    agotado = crear_libro("El Aleph", "978-950-07-0002-8", stock=0, anio=1949)

    assert len(client.get("/libros").json()) == 2
    assert [libro["id"] for libro in client.get("/libros?disponibles=true").json()] == [
        disponible["id"]
    ]
    assert client.get(f"/libros/{disponible['id']}").json()["titulo"] == "Ficciones"

    actualizado = client.put(
        f"/libros/{agotado['id']}",
        json={"titulo": "El Aleph y otros cuentos", "isbn": agotado["isbn"], "stock": 1, "anio": 1949},
    )
    assert actualizado.status_code == 200
    assert actualizado.json()["stock"] == 1
    assert client.delete(f"/libros/{agotado['id']}").status_code == 204
    assert client.get(f"/libros/{agotado['id']}").status_code == 404


def test_isbn_duplicado_stock_invalido_y_recursos(client, crear_libro):
    libro = crear_libro()
    duplicado = client.post(
        "/libros/",
        json={"titulo": "Duplicado", "isbn": libro["isbn"], "stock": 1},
    )
    assert duplicado.status_code == 409
    assert client.post(
        "/libros", json={"titulo": "Inválido", "isbn": "abc", "stock": -1}
    ).status_code == 422
    assert client.get("/libros/999").status_code == 404
    assert client.put(
        "/libros/999",
        json={"titulo": "No existe", "isbn": "isbn-999", "stock": 1},
    ).status_code == 404
    assert client.delete("/libros/999").status_code == 404


def test_asociar_autor_incluye_autores_en_respuesta(client, crear_libro, crear_autor):
    libro = crear_libro()
    autor = crear_autor()

    respuesta = client.post(f"/libros/{libro['id']}/autores/{autor['id']}")
    assert respuesta.status_code == 200
    assert respuesta.json()["autores"] == [autor]
    assert client.post(f"/libros/{libro['id']}/autores/{autor['id']}").status_code == 200
    assert client.post("/libros/999/autores/999").status_code == 404
    assert client.post(f"/libros/{libro['id']}/autores/999").status_code == 404


def test_actualizar_isbn_duplicado_y_no_borrar_libro_prestado(
    client, crear_libro, crear_socio
):
    libro = crear_libro()
    otro_libro = crear_libro("Otro libro", "isbn-otro", stock=1)
    socio = crear_socio()
    assert client.post(
        "/prestamos", json={"socio_id": socio["id"], "libro_id": libro["id"]}
    ).status_code == 201

    duplicado = client.put(
        f"/libros/{otro_libro['id']}",
        json={
            "titulo": "ISBN repetido",
            "isbn": libro["isbn"],
            "stock": otro_libro["stock"],
            "anio": otro_libro["anio"],
        },
    )
    assert duplicado.status_code == 409
    assert client.delete(f"/libros/{libro['id']}").status_code == 409
