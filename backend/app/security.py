"""Autenticacion con la cabecera X-API-Key."""

import secrets
from typing import Annotated

from fastapi import Header, HTTPException, status

from app.config import obtener_api_key


def verificar_api_key(x_api_key: Annotated[str | None, Header()] = None) -> None:
    esperada = obtener_api_key()
    # TODO C3
    if (
        not esperada
        or not x_api_key
        or not secrets.compare_digest(esperada.encode(), x_api_key.encode())
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Falta la API KEY o no coincide",
        )
