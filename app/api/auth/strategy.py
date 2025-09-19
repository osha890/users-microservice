from typing import Any

from fastapi_users.authentication import JWTStrategy
from fastapi_users.jwt import generate_jwt

from core.models import User


class CustomJWTStrategy(JWTStrategy):
    async def write_token(self, user: User) -> str:
        data: dict[str, Any] = {
            "sub": str(user.id),
            "aud": self.token_audience,
            "is_superuser": user.is_superuser,
            "role": user.role,
        }
        return generate_jwt(
            data,
            self.encode_key,
            self.lifetime_seconds,
            algorithm=self.algorithm,
        )
