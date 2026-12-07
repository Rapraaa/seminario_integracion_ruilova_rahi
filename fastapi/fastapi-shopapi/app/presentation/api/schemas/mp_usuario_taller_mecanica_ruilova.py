# app/presentation/api/schemas/mp_usuario_taller_mecanica_ruilova.py
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class UsuarioTallerOut(BaseModel):
    id: int
    usuario: str
    email: str
    nombre: str
    apellido: str
    es_mecanico: bool
    esta_activo: bool
    fecha_registro: datetime

    model_config = ConfigDict(from_attributes=True)
