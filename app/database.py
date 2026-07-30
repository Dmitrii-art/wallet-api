import os
from sqlalchemy.orm import DeclarativeBase, declarative_base
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

print(f"DEBUG (database.py): DATABASE_URL = {os.getenv('DATABASE_URL')}")

SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://user:password@db/wallets"
)

async_engine = create_async_engine(SQLALCHEMY_DATABASE_URL, echo=True, future=True)
async_session_maker = async_sessionmaker(
    async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

Base = declarative_base()  # точно без скобок с аргументами

async def init_db():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

database = async_session_maker()
