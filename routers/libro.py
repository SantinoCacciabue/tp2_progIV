from fastapi import APIRouter, Response, status

from dependencies import LibroServiceDep
from routers.model.libro import LibroConAutoresResponse, LibroRequest, LibroResponse, LibroUpdate

router = APIRouter(prefix="/libros", tags=["Libros"])


@router.get("", response_model=list[LibroResponse])
def listar_libros(service: LibroServiceDep, disponibles: bool = False):
    return service.get_libros(disponibles)


@router.get("/{libro_id}", response_model=LibroConAutoresResponse)
def obtener_libro(libro_id: int, service: LibroServiceDep):
    return service.get_libro_by_id(libro_id)


@router.post("", response_model=LibroResponse, status_code=status.HTTP_201_CREATED)
def crear_libro(datos: LibroRequest, service: LibroServiceDep):
    return service.create_libro(datos)


@router.put("/{libro_id}", response_model=LibroResponse)
def actualizar_libro(libro_id: int, datos: LibroUpdate, service: LibroServiceDep):
    return service.update_libro(libro_id, datos)


@router.delete("/{libro_id}", status_code=status.HTTP_204_NO_CONTENT)
def borrar_libro(libro_id: int, service: LibroServiceDep):
    service.delete_libro(libro_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/{libro_id}/autores/{autor_id}", response_model=LibroConAutoresResponse)
def agregar_autor_a_libro(libro_id: int, autor_id: int, service: LibroServiceDep):
    return service.agregar_autor(libro_id, autor_id)
