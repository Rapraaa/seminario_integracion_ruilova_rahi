# app/domain/entities/mp_orden_trabajo_mecanica_ruilova.py
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal

from app.domain.entities.mp_repuesto_mecanica_ruilova import Repuesto
from app.domain.entities.mp_usuario_taller_mecanica_ruilova import UsuarioTaller

ESTADOS_ORDEN = ["pendiente", "aprobada", "en_reparacion", "entregada", "cancelada"]


@dataclass
class ItemOrden:
    id: int | None
    orden_id: int | None
    repuesto_id: int
    cantidad: int
    precio_unitario: Decimal
    repuesto: Repuesto | None = None

    @property
    def subtotal(self) -> float:
        return float(self.precio_unitario) * self.cantidad


@dataclass
class OrdenTrabajo:
    id: int | None
    cliente_id: int
    estado: str = "pendiente"
    total: Decimal = Decimal("0")
    creada_en: datetime | None = None
    actualizada_en: datetime | None = None
    cliente: UsuarioTaller | None = None
    items: list[ItemOrden] = field(default_factory=list)

    @property
    def num_items(self) -> int:
        return len(self.items)

    def recalcular_total(self) -> None:
        """Regla de negocio: el total SIEMPRE se calcula con los repuestos
        de la orden, nunca se acepta un total enviado por el cliente."""
        self.total = sum((item.precio_unitario * item.cantidad for item in self.items), Decimal("0"))

    def buscar_item_por_repuesto(self, repuesto_id: int) -> ItemOrden | None:
        return next((item for item in self.items if item.repuesto_id == repuesto_id), None)
