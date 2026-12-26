from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from services.gateway.core.settings import Settings

engine = create_async_engine(Settings.DATABASE_URL)
session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_db_session():
    async with session() as async_session:
        yield async_session