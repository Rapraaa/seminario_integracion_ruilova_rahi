# tests/mp_test_entities_mecanica_ruilova.py
# Ejecutar con: uv run pytest tests/mp_test_entities_mecanica_ruilova.py
from decimal import Decimal

from app.domain.entities.mp_orden_trabajo_mecanica_ruilova import ItemOrden, OrdenTrabajo
from app.domain.entities.mp_repuesto_mecanica_ruilova import Repuesto


def test_repuesto_precio_con_iva():
    repuesto = Repuesto(id=1, nombre="Pastillas de freno", precio=Decimal("10.00"), categoria_id=1)
    assert repuesto.precio_con_iva == 11.5


def test_repuesto_hay_stock():
    assert Repuesto(id=1, nombre="Bujia", precio=Decimal("1"), categoria_id=1, stock=0).hay_stock is False
    assert Repuesto(id=1, nombre="Bujia", precio=Decimal("1"), categoria_id=1, stock=5).hay_stock is True


def test_orden_recalcular_total_suma_items():
    orden = OrdenTrabajo(id=1, cliente_id=1)
    orden.items = [
        ItemOrden(id=1, orden_id=1, repuesto_id=1, cantidad=2, precio_unitario=Decimal("10.00")),
        ItemOrden(id=2, orden_id=1, repuesto_id=2, cantidad=1, precio_unitario=Decimal("5.50")),
    ]
    orden.recalcular_total()
    assert orden.total == Decimal("25.50")
    assert orden.num_items == 2


def test_orden_buscar_item_por_repuesto():
    orden = OrdenTrabajo(id=1, cliente_id=1)
    item = ItemOrden(id=1, orden_id=1, repuesto_id=42, cantidad=1, precio_unitario=Decimal("1"))
    orden.items = [item]
    assert orden.buscar_item_por_repuesto(42) is item
    assert orden.buscar_item_por_repuesto(99) is None


def test_item_orden_subtotal():
    item = ItemOrden(id=1, orden_id=1, repuesto_id=1, cantidad=3, precio_unitario=Decimal("4.00"))
    assert item.subtotal == 12.0
