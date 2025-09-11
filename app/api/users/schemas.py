from fastapi_users import schemas

from core.models.enums.user_role import UserRole


class UserRead(schemas.BaseUser[int]):
    role: UserRole


class UserCreate(schemas.BaseUserCreate):
    role: UserRole = UserRole.BUYER


class UserUpdate(schemas.BaseUserUpdate):
    role: UserRole | None = None
