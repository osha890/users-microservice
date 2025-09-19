from typing import Any

from fastapi_users import models
from fastapi_users.authentication import JWTStrategy
from fastapi_users.jwt import generate_jwt


class CustomJWTStrategy(JWTStrategy):
    def __init__(
        self,
        refresh_lifetime_seconds,
        *args,
        **kwargs,
    ):
        self.refresh_lifetime_seconds = refresh_lifetime_seconds
        super().__init__(*args, **kwargs)

    async def write_token(self, user: models.UP) -> str:
        data: dict[str, Any] = {
            "sub": str(user.id),
            "aud": self.token_audience,
            "is_superuser": user.is_superuser,
        }
        return self.generate_jwt_by_data(
            data=data,
            lifetime_seconds=self.lifetime_seconds,
        )

    async def write_refresh_token(self, user: models.UP):
        data: dict[str, Any] = {
            "sub": str(user.id),
            "aud": self.token_audience,
        }
        return self.generate_jwt_by_data(
            data=data,
            lifetime_seconds=self.refresh_lifetime_seconds,
        )

    def generate_jwt_by_data(
        self,
        data: dict[str, Any],
        lifetime_seconds: int,
    ):
        return generate_jwt(
            data=data,
            secret=self.encode_key,
            lifetime_seconds=lifetime_seconds,
            algorithm=self.algorithm,
        )
