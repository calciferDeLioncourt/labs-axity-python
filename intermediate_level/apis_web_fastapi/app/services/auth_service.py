"""
Servicios autenticación.
"""

from fastapi import HTTPException, status

from app.core.logger import logger
from app.core.security import create_access_token

# Usuario mock temporal
FAKE_USER = {
    "username": "admin",
    "password": "admin123",
}


def login_user(
    username: str,
    password: str,
) -> str:
    """
    Realiza autenticación usuario.
    """

    if username != FAKE_USER["username"] or password != FAKE_USER["password"]:

        logger.warning(
            "Intento login inválido",
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas",
        )

    access_token = create_access_token(
        data={
            "sub": username,
        },
    )

    logger.info(
        "Login exitoso",
    )

    return access_token
