from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTable, SQLAlchemyUserDatabase
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import Base
from core.models.mixins import IdIntPkMixin


class User(SQLAlchemyBaseUserTable[int], Base, IdIntPkMixin):

    @classmethod
    async def get_db(cls, session: AsyncSession):
        return SQLAlchemyUserDatabase(session, cls)