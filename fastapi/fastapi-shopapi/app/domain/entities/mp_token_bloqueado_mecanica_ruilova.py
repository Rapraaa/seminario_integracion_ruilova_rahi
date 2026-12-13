# app/domain/entities/mp_token_bloqueado_mecanica_ruilova.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class TokenBloqueado:
    id: int | None
    jti: str
    bloqueado_en: datetime | None = None
