from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTable

from core.models import Base
from core.models.mixins import IdIntPkMixin


class User(SQLAlchemyBaseUserTable[int], Base, IdIntPkMixin):
    pass