from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from loguru import logger

from actions.create_superuser import create_superuser
from api import router as api_router
from core.config import settings
from core.db_helper import db_helper


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Startup...")
    is_connected = await db_helper.test_connection()
    if is_connected:
        await create_superuser()
    yield
    logger.info("Shutdown...")
    await db_helper.dispose()


main_app = FastAPI(
    lifespan=lifespan,
)

main_app.include_router(api_router)


if __name__ == "__main__":
    uvicorn.run(
        "main:main_app",
        host=settings.run.host,
        port=settings.run.port,
        reload=True,
    )
