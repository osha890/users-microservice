from fastapi_users import FastAPIUsers

from api.auth.backend import auth_backend
from api.users.dependencies import get_user_manager
from core.models import User

fastapi_users_router_provider = FastAPIUsers[User, int](
    get_user_manager,
    [auth_backend],
)
