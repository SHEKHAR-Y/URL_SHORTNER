import pytest_asyncio
from collections.abc import AsyncGenerator
from sqlalchemy.pool import NullPool

from app.core.config import get_settings
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)

from app.core.database import Base, get_db
from app.main import app


settings = get_settings()

TEST_DB_URL = str(settings.test_database_url)

engine = create_async_engine(
    url=TEST_DB_URL,
    poolclass=NullPool,
)

TestSession = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autoflush=False,
    expire_on_commit=False,
)


async def override_get_db() -> AsyncGenerator[AsyncSession, None]:
    async with engine.connect() as conn:

        transaction = await conn.begin()

        async with AsyncSession(
            bind=conn,
            autoflush=False,
            expire_on_commit=False,
            join_transaction_mode="create_savepoint",
        ) as session:

            yield session

        await transaction.rollback()


app.dependency_overrides[get_db] = override_get_db


@pytest_asyncio.fixture
async def db_session() -> AsyncGenerator[AsyncSession, None]:

    async with TestSession() as session:
        yield session


@pytest_asyncio.fixture
async def test_client() -> AsyncGenerator[AsyncClient, None]:

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        yield client
