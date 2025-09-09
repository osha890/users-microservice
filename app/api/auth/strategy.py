from fastapi_users.authentication import JWTStrategy

from core.config import settings


def get_jwt_strategy(
        private_key: str = settings.jwt.private_key_path.read_text(),
        public_key: str = settings.jwt.public_key_path.read_text(),
        lifetime_seconds: int = settings.jwt.lifetime_seconds,
        algorithm: str = settings.jwt.algorithm,
) -> JWTStrategy:
    return JWTStrategy(
        secret=private_key,
        lifetime_seconds=lifetime_seconds,
        algorithm=algorithm,
        public_key=public_key,
    )
