import os
import asyncio
from typing import AsyncGenerator

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import select
from sqlalchemy.orm import declarative_base

from app.database import Base
from app.models import Wallet

TEST_DATABASE_URL = os.getenv("DATABASE_URL")
if not TEST_DATABASE_URL:
    raise RuntimeError("DATABASE_URL must be set for tests")

test_engine = create_async_engine(TEST_DATABASE_URL, echo=False, future=True)
test_session_maker = async_sessionmaker(
    test_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

@pytest.fixture(scope="session")
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    # Создаём таблицы один раз на сессию тестов
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with test_session_maker() as session:
        yield session
        # Очистка данных после всех тестов
        await session.execute(Wallet.__table__.delete())
        await session.commit()

@pytest.fixture
async def client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """Клиент для вызова API. Используем реальный адрес приложения."""
    async with AsyncClient(base_url="http://localhost:8000", timeout=10.0, follow_redirects=True) as ac:
        yield ac
