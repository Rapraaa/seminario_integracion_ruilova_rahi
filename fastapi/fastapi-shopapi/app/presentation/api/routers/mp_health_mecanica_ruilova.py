# app/presentation/api/routers/mp_health_mecanica_ruilova.py
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health/")
def estado_taller() -> dict[str, str]:
    """Endpoint de salud del taller."""
    return {"status": "ok", "taller": "Taller Mecanico Ruilova", "version": "1.0"}
