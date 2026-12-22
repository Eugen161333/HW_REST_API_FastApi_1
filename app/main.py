from contextlib import asynccontextmanager

from fastapi import FastAPI

from . import models  # noqa: F401 — регистрирует модели перед созданием таблиц
from .database import Base, engine
from .routers import router as advertisement_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(title="Advertisement Service", lifespan=lifespan)
app.include_router(advertisement_router)
