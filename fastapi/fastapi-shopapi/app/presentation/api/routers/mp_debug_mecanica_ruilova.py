# app/presentation/api/routers/mp_debug_mecanica_ruilova.py
from datetime import datetime, timezone

from fastapi import APIRouter

from app.presentation.api.schemas.mp_usuario_taller_mecanica_ruilova import UsuarioTallerOut

router = APIRouter(tags=["debug"])


@router.get("/_debug/mecanico-ejemplo/", response_model=UsuarioTallerOut)
def mecanico_ejemplo() -> UsuarioTallerOut:
    return UsuarioTallerOut(
        id=999,
        usuario="rahi_ruilova",
        email="mecanico@tallerruilova.test",
        nombre="Rahi",
        apellido="Ruilova",
        es_mecanico=True,
        esta_activo=True,
        fecha_registro=datetime.now(timezone.utc),
    )
