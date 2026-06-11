"""DrawGuess AI - FastAPI Backend."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.redis import redis_client
from app.ml.inference import ModelInference
from app.websocket.handler import ws_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis_client.connect()
    app.state.model = ModelInference(settings.ML_MODEL_PATH)
    yield
    await redis_client.disconnect()


app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.API_V1_PREFIX)
app.include_router(ws_router)


@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "drawguess-backend"}
