"""
Schemas autenticación.
"""

from pydantic import BaseModel


class TokenSchema(BaseModel):
    """
    Schema respuesta token.
    """

    access_token: str

    token_type: str


class LoginSchema(BaseModel):
    """
    Schema login.
    """

    username: str

    password: str
