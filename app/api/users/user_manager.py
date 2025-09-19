from fastapi_users import BaseUserManager, IntegerIDMixin
from starlette.requests import Request
from loguru import logger

from core.models import User


class UserManager(IntegerIDMixin, BaseUserManager[User, int]):

    async def on_after_register(self, user: User, request: Request | None = None):
        logger.info("User {} has registered.", user.id)
