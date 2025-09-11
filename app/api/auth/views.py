from typing import Annotated

from fastapi import APIRouter, Header
from fastapi import Depends

from api.auth.backend import auth_backend
from api.auth.dependencies import get_jwt_strategy
from api.auth.router_provider import fastapi_users_router_provider
from api.auth.strategy import CustomJWTStrategy
from api.users.dependencies import get_user_manager
from api.users.schemas import UserRead, UserCreate
from api.users.user_manager import UserManager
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


@router.post("/refresh-tokens")
async def refresh_tokens(
    refresh_token: Annotated[str, Header(alias="refresh-token")],
    strategy: Annotated[CustomJWTStrategy, Depends(get_jwt_strategy)],
    user_manager: Annotated[UserManager, Depends(get_user_manager)],
):
    user = await strategy.read_token(
        token=refresh_token,
        user_manager=user_manager,
    )
    return await auth_backend.get_token_pair_response(strategy, user)
