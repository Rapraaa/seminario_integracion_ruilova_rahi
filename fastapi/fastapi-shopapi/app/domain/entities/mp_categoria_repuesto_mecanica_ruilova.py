# app/domain/entities/mp_categoria_repuesto_mecanica_ruilova.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class CategoriaRepuesto:
    id: int | None
    nombre: str
    slug: str
    descripcion: str = ""
    esta_activa: bool = True
    creada_en: datetime | None = None
