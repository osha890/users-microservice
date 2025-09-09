from fastapi import APIRouter
from fastapi_users import FastAPIUsers

from api.auth.backend import auth_backend
from api.users.dependencies import get_user_manager
from api.users.schemas import UserRead, UserCreate
from core.config import settings
from core.models import User

fastapi_users = FastAPIUsers[User, int](
    get_user_manager,
    [auth_backend],
)

router = APIRouter(prefix=settings.api.auth, tags=["Auth"])

# /login
# /logout
router.include_router(
    fastapi_users.get_auth_router(auth_backend),
)

# /register
router.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
)
