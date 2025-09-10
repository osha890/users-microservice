from typing import Any

from fastapi_users import models
from fastapi_users.authentication import JWTStrategy
from fastapi_users.jwt import generate_jwt


class CustomJWTStrategy(JWTStrategy):
    async def write_token(self, user: models.UP) -> str:
        data: dict[str, Any] = {
            "sub": str(user.id),
            "aud": self.token_audience,
            "is_superuser": user.is_superuser,
        }
        return generate_jwt(
            data,
            self.encode_key,
            self.lifetime_seconds,
            algorithm=self.algorithm,
        )
