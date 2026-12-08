from fastapi import APIRouter, Response, status

from dependencies import AutorServiceDep
from routers.model.autor import AutorRequest, AutorResponse

router = APIRouter(prefix="/autores", tags=["Autores"])


@router.get("", response_model=list[AutorResponse])
def listar_autores(service: AutorServiceDep):
    return service.get_autores()


@router.get("/{autor_id}", response_model=AutorResponse)
def obtener_autor(autor_id: int, service: AutorServiceDep):
    return service.get_autor_by_id(autor_id)


@router.post("", response_model=AutorResponse, status_code=status.HTTP_201_CREATED)
def crear_autor(datos: AutorRequest, service: AutorServiceDep):
    return service.create_autor(datos)


@router.put("/{autor_id}", response_model=AutorResponse)
def actualizar_autor(autor_id: int, datos: AutorRequest, service: AutorServiceDep):
    return service.update_autor(autor_id, datos)


@router.delete("/{autor_id}", status_code=status.HTTP_204_NO_CONTENT)
def borrar_autor(autor_id: int, service: AutorServiceDep):
    service.delete_autor(autor_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
