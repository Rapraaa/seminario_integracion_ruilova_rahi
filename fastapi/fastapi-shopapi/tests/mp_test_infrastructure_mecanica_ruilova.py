# tests/mp_test_infrastructure_mecanica_ruilova.py
# Ejecutar con: uv run pytest tests/mp_test_infrastructure_mecanica_ruilova.py
from sqlalchemy import text

from app.infrastructure.db.mp_database_mecanica_ruilova import SessionTaller, engine_taller


def test_engine_taller_conecta():
    with engine_taller.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        assert result.scalar() == 1


def test_session_taller_usable():
    db = SessionTaller()
    try:
        assert db.execute(text("SELECT 1")).scalar() == 1
    finally:
        db.close()
