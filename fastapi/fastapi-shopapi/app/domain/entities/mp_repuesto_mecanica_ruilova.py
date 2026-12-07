# app/domain/entities/mp_repuesto_mecanica_ruilova.py
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.domain.entities.mp_categoria_repuesto_mecanica_ruilova import CategoriaRepuesto

TASA_IVA = Decimal("0.15")


@dataclass
class Repuesto:
    id: int | None
    nombre: str
    precio: Decimal
    categoria_id: int
    descripcion: str = ""
    stock: int = 0
    esta_activo: bool = True
    imagen: str | None = None
    categoria: CategoriaRepuesto | None = None
    creado_en: datetime | None = None
    actualizado_en: datetime | None = None

    @property
    def precio_con_iva(self) -> float:
        """Regla de negocio: IVA del 15 % sobre el precio base del repuesto."""
        return float(round(self.precio * (1 + TASA_IVA), 2))

    @property
    def hay_stock(self) -> bool:
        return self.stock > 0
