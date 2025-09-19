from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer

from api.auth.views import router as auth_router
from api.users.views import router as users_router
from core.config import settings

http_bearer = HTTPBearer(auto_error=False)

router = APIRouter(
    prefix=settings.api.prefix,
    dependencies=[Depends(http_bearer)],
)

router.include_router(auth_router)
router.include_router(users_router)
