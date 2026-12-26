from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
import aio_pika
from services.gateway.core.settings import settings
from services.gateway.core.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    connection = await aio_pika.connect_robust(settings.RABBITMQ_URL)
    app.state.rabbitmq = connection
    yield
    # shutdown
    await connection.close()
    await engine.dispose()

app = FastAPI(
    title="Nestor", description="Anomaly scanning system", version="0.1", lifespan=lifespan
)

