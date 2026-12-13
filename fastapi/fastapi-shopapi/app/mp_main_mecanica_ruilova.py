# app/mp_main_mecanica_ruilova.py
# Punto de entrada del taller: `uvicorn app.mp_main_mecanica_ruilova:app`.
# La app en sí vive en la capa de presentación (Frameworks & Drivers).
from app.presentation.mp_main_mecanica_ruilova import app  # noqa: F401
