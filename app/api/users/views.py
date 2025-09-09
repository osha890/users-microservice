from fastapi import APIRouter

from api.auth.router_provider import fastapi_users_router_provider
from api.users.schemas import UserRead, UserUpdate
from core.config import settings

router = APIRouter(
    prefix=settings.api.users,
    tags=["Users"],
)

router.include_router(
    fastapi_users_router_provider.get_users_router(UserRead, UserUpdate),
)
