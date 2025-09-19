from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTable, SQLAlchemyUserDatabase
from sqlalchemy import String
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import Mapped, mapped_column

from core.models import Base
from core.models.enums.user_role import UserRole
from core.models.mixins import IdIntPkMixin


class User(SQLAlchemyBaseUserTable[int], Base, IdIntPkMixin):
    role: Mapped[str] = mapped_column(
        String,
        nullable=False,
        default=UserRole.BUYER.value,
        server_default=UserRole.BUYER.value,
    )

    @classmethod
    async def get_db(cls, session: AsyncSession):
        return SQLAlchemyUserDatabase(session, cls)
