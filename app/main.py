from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import models  # noqa: F401 — регистрирует модели перед create_all
from app.database import Base, SessionLocal, engine
from app.routers import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Advertisement Service", lifespan=lifespan)
app.include_router(router)
