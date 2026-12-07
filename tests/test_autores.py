def test_crud_autores(client, crear_autor):
    autor = crear_autor()
    assert client.get("/autores").json() == [autor]
    assert client.get(f"/autores/{autor['id']}").json() == autor

    actualizado = client.put(
        f"/autores/{autor['id']}",
        json={"nombre": "Borges", "nacionalidad": "Argentina"},
    )
    assert actualizado.status_code == 200
    assert actualizado.json()["nombre"] == "Borges"
    assert client.delete(f"/autores/{autor['id']}").status_code == 204
    assert client.get(f"/autores/{autor['id']}").status_code == 404


def test_autor_inexistente_y_entrada_invalida(client):
    assert client.get("/autores/999").status_code == 404
    assert client.put(
        "/autores/999", json={"nombre": "Nombre", "nacionalidad": None}
    ).status_code == 404
    assert client.delete("/autores/999").status_code == 404
    assert client.post("/autores", json={"nombre": ""}).status_code == 422
