
import pytest_asyncio

from collections.abc import AsyncGenerator
from sqlalchemy.pool import NullPool
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    AsyncConnection,
    AsyncSession,
)

from app.core.config import get_settings
from httpx import ASGITransport, AsyncClient

from app.core.database import get_db
from app.main import app


settings = get_settings()

engine = create_async_engine(
    url=str(settings.test_database_url),
    poolclass=NullPool,
)


# One connection and transaction per test
@pytest_asyncio.fixture
async def db_connection() -> AsyncGenerator[AsyncConnection, None]:

    async with engine.connect() as conn:

        transaction = await conn.begin()

        try:
            yield conn

        finally:
            if transaction.is_active:
                await transaction.rollback()


# Direct database access inside tests
@pytest_asyncio.fixture
async def db_session(
    db_connection: AsyncConnection,
) -> AsyncGenerator[AsyncSession, None]:

    async with AsyncSession(
        bind=db_connection,
        autoflush=False,
        expire_on_commit=False,
        join_transaction_mode="create_savepoint",
    ) as session:

        yield session


# FastAPI dependency override
@pytest_asyncio.fixture
async def override_get_db(
    db_connection: AsyncConnection,
):

    async def _override_get_db():

        async with AsyncSession(
            bind=db_connection,
            autoflush=False,
            expire_on_commit=False,
            join_transaction_mode="create_savepoint",
        ) as session:

            yield session

    previous_override = app.dependency_overrides.get(get_db)

    app.dependency_overrides[get_db] = _override_get_db

    try:
        yield

    finally:
        if previous_override is None:
            app.dependency_overrides.pop(get_db, None)
        else:
            app.dependency_overrides[get_db] = previous_override


# HTTP client
@pytest_asyncio.fixture
async def test_client(
    override_get_db,
) -> AsyncGenerator[AsyncClient, None]:

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:

        yield client
