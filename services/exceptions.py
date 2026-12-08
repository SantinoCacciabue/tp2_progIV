class ServiceError(Exception):
    status_code = 400
    detail = "Error al procesar la solicitud"

    def __init__(self, detail: str | None = None) -> None:
        self.detail = detail or type(self).detail
        super().__init__(self.detail)


class NotFoundError(ServiceError):
    status_code = 404


class ConflictError(ServiceError):
    status_code = 409


class ForbiddenError(ServiceError):
    status_code = 403


class AutorNoEncontradoError(NotFoundError):
    detail = "Autor no encontrado"


class LibroNoEncontradoError(NotFoundError):
    detail = "Libro no encontrado"


class SocioNoEncontradoError(NotFoundError):
    detail = "Socio no encontrado"


class PrestamoNoEncontradoError(NotFoundError):
    detail = "Préstamo no encontrado"


class AutorAsociadoError(ConflictError):
    detail = "No se puede eliminar un autor asociado a libros"


class LibroAsociadoError(ConflictError):
    detail = "No se puede eliminar un libro asociado a préstamos"


class SocioAsociadoError(ConflictError):
    detail = "No se puede eliminar un socio asociado a préstamos"


class SocioInactivoError(ForbiddenError):
    detail = "El socio está inactivo"


class MaxPrestamosActivosError(ConflictError):
    def __init__(self) -> None:
        super().__init__("El socio no puede tener más de 3 préstamos activos")


class LibroSinStockError(ConflictError):
    detail = "No hay stock disponible"


class PrestamoYaDevueltoError(ConflictError):
    detail = "El préstamo ya fue devuelto"
