from fastapi import APIRouter

from api.auth.backend import auth_backend
from api.auth.router_provider import fastapi_users_router_provider
from api.users.schemas import UserRead, UserCreate
from core.config import settings


router = APIRouter(
    prefix=settings.api.auth,
    tags=["Auth"],
)

# /login
# /logout
router.include_router(
    fastapi_users_router_provider.get_auth_router(auth_backend),
)

# /register
router.include_router(
    fastapi_users_router_provider.get_register_router(UserRead, UserCreate),
)
