import pytest_asyncio
from collections.abc import AsyncGenerator

from app.core.config import get_settings
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.pool import StaticPool
from app.core.database import Base, get_db
from app.main import app


settings = get_settings()

TEST_DB_URL = settings.test_database_url
engine = create_async_engine(
    url=TEST_DB_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestSession = async_sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False
)

async def override_get_db() -> AsyncGenerator[AsyncSession, None]:
    with TestSession as Session:
        yield Session

app.dependency_overrides[get_db] = override_get_db

@pytest_asyncio.fixture
async def db_session():
    with TestSession as Session:
        yield Session