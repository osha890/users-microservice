from fastapi import APIRouter

from api.auth.views import router as auth_router
from api.users.views import router as users_router
from core.config import settings

router = APIRouter(
    prefix=settings.api.prefix,
)

router.include_router(auth_router)
router.include_router(users_router)
