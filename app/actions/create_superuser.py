import contextlib
from fastapi_users.exceptions import UserAlreadyExists
from loguru import logger
from pydantic import EmailStr

from api.users.dependencies import get_user_db, get_user_manager
from api.users.schemas import UserCreate
from core.config import settings
from core.db_helper import db_helper
from core.models.enums.user_role import UserRole

get_user_db_context = contextlib.asynccontextmanager(get_user_db)
get_user_manager_context = contextlib.asynccontextmanager(get_user_manager)


async def create_superuser(
    email: EmailStr = settings.admin.email,
    password: str = settings.admin.password,
):
    try:
        async with db_helper.session_factory() as session:
            async with get_user_db_context(session) as user_db:
                async with get_user_manager_context(user_db) as user_manager:
                    user = await user_manager.create(
                        UserCreate(
                            email=email,
                            password=password,
                            is_active=True,
                            is_superuser=True,
                            is_verified=True,
                            role=UserRole.BUYER,
                        )
                    )
                    logger.info("Superuser created: {}", email)
                    return user
    except UserAlreadyExists:
        logger.info("User with '{}' email already exists", email)
