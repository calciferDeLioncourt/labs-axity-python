"""
Router autenticación.
"""

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.schemas.auth_schema import TokenSchema
from app.services.auth_service import login_user

# Router autenticación
router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/login",
    response_model=TokenSchema,
    summary="Login usuario",
)
def login_endpoint(
    credentials: OAuth2PasswordRequestForm = Depends(),
) -> TokenSchema:
    """
    Endpoint login JWT.
    """

    access_token = login_user(
        username=credentials.username,
        password=credentials.password,
    )

    return TokenSchema(
        access_token=access_token,
        token_type="bearer",
    )
