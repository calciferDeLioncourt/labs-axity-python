from test_intermediate_lvl.application.services.password_service import (
    PasswordService,
)
from test_intermediate_lvl.domain.entities.user import User


class InMemoryUserRepository:

    def __init__(self):

        self.users = {
            "admin": User(
                username="admin",
                hashed_password=(PasswordService.hash_password("123456")),
            )
        }

    def get_by_username(
        self,
        username: str,
    ) -> User | None:

        return self.users.get(username)
