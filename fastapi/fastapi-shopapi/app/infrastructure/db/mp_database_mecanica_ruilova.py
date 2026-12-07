# app/infrastructure/db/mp_database_mecanica_ruilova.py
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.infrastructure.mp_config_mecanica_ruilova import settings_taller

connect_args = {}
if settings_taller.database_url.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine_taller = create_engine(settings_taller.database_url, connect_args=connect_args)
SessionTaller = sessionmaker(autocommit=False, autoflush=False, bind=engine_taller)


class BaseTaller(DeclarativeBase):
    """Base declarativa del taller — detalle de infraestructura (Frameworks & Drivers)."""


def get_db_taller() -> Generator[Session, None, None]:
    db = SessionTaller()
    try:
        yield db
    finally:
        db.close()
