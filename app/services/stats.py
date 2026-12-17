from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.repo.link import URLRepo
from app.core.exception_handler import db_exception_handler 
from app.models.link import URL

class StatsService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = URLRepo(self.db)

    async def get_all_url(self, user_id: UUID):
        async with db_exception_handler(self.db):
            result = await self.repo.get_all_url_for_user(user_id=user_id)
            return result

    async def get_url_stats(self, user_id: UUID, url_id: UUID) -> URL | None:
        async with db_exception_handler(self.db):
            result = await self.repo.get_url_stats(user_id=user_id, url_id=url_id)

            return result
