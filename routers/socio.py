from fastapi import APIRouter, Response, status

from dependencies import PrestamoServiceDep, SocioServiceDep
from routers.model.prestamo import PrestamoResponse
from routers.model.socio import SocioRequest, SocioResponse, SocioUpdate

router = APIRouter(prefix="/socios", tags=["Socios"])


@router.get("", response_model=list[SocioResponse])
def listar_socios(service: SocioServiceDep):
    return service.get_socios()


@router.get("/{socio_id}", response_model=SocioResponse)
def obtener_socio(socio_id: int, service: SocioServiceDep):
    return service.get_socio_by_id(socio_id)


@router.post("", response_model=SocioResponse, status_code=status.HTTP_201_CREATED)
def crear_socio(datos: SocioRequest, service: SocioServiceDep):
    return service.create_socio(datos)


@router.put("/{socio_id}", response_model=SocioResponse)
def actualizar_socio(socio_id: int, datos: SocioUpdate, service: SocioServiceDep):
    return service.update_socio(socio_id, datos)


@router.delete("/{socio_id}", status_code=status.HTTP_204_NO_CONTENT)
def borrar_socio(socio_id: int, service: SocioServiceDep):
    service.delete_socio(socio_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/{socio_id}/prestamos", response_model=list[PrestamoResponse])
def listar_prestamos_socio(
    socio_id: int, service: PrestamoServiceDep, activos: bool = False
):
    return service.get_prestamos_socio(socio_id, activos)
