# app/presentation/mp_main_mecanica_ruilova.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.infrastructure.mp_config_mecanica_ruilova import settings_taller
from app.presentation.api.routers import mp_debug_mecanica_ruilova as debug
from app.presentation.api.routers import mp_health_mecanica_ruilova as health

app = FastAPI(
    title="TallerAPI - Taller Mecanico Ruilova",
    description=(
        "API del taller mecanico: repuestos, clientes y ordenes de trabajo. "
        "Implementada con Clean Architecture (Uncle Bob): domain → "
        "application → infrastructure/presentation, con la regla de "
        "dependencia apuntando siempre hacia adentro."
    ),
    version="1.0.0",
    contact={"name": "Taller Mecanico Ruilova", "email": "soporte@tallerruilova.dev"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings_taller.cors_allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api")
app.include_router(debug.router, prefix="/api")

settings_taller.MEDIA_ROOT.mkdir(parents=True, exist_ok=True)
app.mount(settings_taller.MEDIA_URL, StaticFiles(directory=settings_taller.MEDIA_ROOT), name="media")
