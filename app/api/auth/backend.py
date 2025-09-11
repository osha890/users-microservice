from fastapi_users import models
from fastapi_users.authentication import AuthenticationBackend, Strategy
from fastapi import Response
from fastapi_users.schemas import model_dump
from starlette.responses import JSONResponse

from api.auth.dependencies import get_jwt_strategy
from api.auth.schemas import TokenResponse
from api.auth.strategy import CustomJWTStrategy
from api.auth.transport import bearer_transport


class CustomAuthenticationBackend(AuthenticationBackend):
    async def login(self, strategy: CustomJWTStrategy, user: models.UP) -> Response:
        return await self.get_token_pair_response(strategy, user)

    @staticmethod
    async def get_token_pair_response(strategy: CustomJWTStrategy, user: models.UP):
        access_token = await strategy.write_token(user)
        refresh_token = await strategy.write_refresh_token(user)
        response = TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )
        return JSONResponse(model_dump(response))


auth_backend = CustomAuthenticationBackend(
    name="jwt",
    transport=bearer_transport,
    get_strategy=get_jwt_strategy,
)
