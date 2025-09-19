from fastapi_users.authentication import JWTStrategy

from api.auth.strategy import CustomJWTStrategy
from core.config import settings


def get_jwt_strategy() -> JWTStrategy:
    return CustomJWTStrategy(
        secret=settings.jwt.private_key_path.read_text(),
        lifetime_seconds=settings.jwt.lifetime_seconds,
        algorithm=settings.jwt.algorithm,
        public_key=settings.jwt.public_key_path.read_text(),
        refresh_lifetime_seconds=settings.jwt.refresh_lifetime_seconds,
    )
