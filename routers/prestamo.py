from datetime import date

from fastapi import APIRouter, Query, status

from dependencies import PrestamoServiceDep
from routers.model.prestamo import PrestamoRequest, PrestamoResponse

router = APIRouter(prefix="/prestamos", tags=["Préstamos"])


@router.post("", response_model=PrestamoResponse, status_code=status.HTTP_201_CREATED)
def prestar_libro(datos: PrestamoRequest, service: PrestamoServiceDep):
    return service.prestar_libro(datos.socio_id, datos.libro_id, datos.fecha_prestamo)


@router.get("", response_model=list[PrestamoResponse])
def listar_prestamos(service: PrestamoServiceDep):
    return service.get_prestamos()


@router.get("/{prestamo_id}", response_model=PrestamoResponse)
def obtener_prestamo(prestamo_id: int, service: PrestamoServiceDep):
    return service.get_prestamo_by_id(prestamo_id)


@router.post("/{prestamo_id}/devolucion", response_model=PrestamoResponse)
def devolver_libro(
    prestamo_id: int,
    service: PrestamoServiceDep,
    fecha_devolucion: date | None = Query(default=None),
):
    return service.devolver_libro(prestamo_id, fecha_devolucion)
