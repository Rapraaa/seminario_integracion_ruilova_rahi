# tests/mp_test_health_mecanica_ruilova.py
# Ejecutar con: uv run pytest tests/mp_test_health_mecanica_ruilova.py
import pytest
from fastapi.testclient import TestClient

from app.mp_main_mecanica_ruilova import app


@pytest.fixture()
def client() -> TestClient:
    return TestClient(app)


def test_estado_taller(client):
    response = client.get("/api/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "taller": "Taller Mecanico Ruilova", "version": "1.0"}


def test_debug_mecanico_ejemplo(client):
    response = client.get("/api/_debug/mecanico-ejemplo/")
    assert response.status_code == 200
    body = response.json()
    assert body["usuario"] == "rahi_ruilova"
    assert "clave_hasheada" not in body
