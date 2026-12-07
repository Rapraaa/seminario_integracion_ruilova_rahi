# app/domain/entities/mp_usuario_taller_mecanica_ruilova.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class UsuarioTaller:
    """Usuario del taller: puede ser un cliente o un mecanico (es_mecanico).
    Igual que User, no sabe nada de SQLAlchemy ni de Pydantic.
    """

    id: int | None
    usuario: str
    email: str
    clave_hasheada: str
    nombre: str = ""
    apellido: str = ""
    es_mecanico: bool = False
    esta_activo: bool = True
    fecha_registro: datetime | None = None
    avatar: str | None = None
