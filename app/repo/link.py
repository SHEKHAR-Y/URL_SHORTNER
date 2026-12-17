from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from app.models.link import URL
from uuid import UUID

class URLRepo():
    def __init__(self, db: AsyncSession):
        self.db = db

    async def store_url(self, data: URL) -> URL | None:
        self.db.add(data)
        return data

    async def check_url(self, url_id: UUID) -> URL | None:
        statement = select(URL).where(URL.id == url_id)

        result = await self.db.scalar(statement=statement)
        return result 

    async def increment_click_count(self, url_id: UUID):
        statement = update(URL).where(URL.id == url_id).values(click_counter = URL.click_counter + 1)

        await self.db.execute(statement=statement)
        await self.db.commit()

    async def get_all_url_for_user(self, user_id: UUID) -> list[URL] | None:
        statement = select(URL).where(URL.user_id==user_id)

        result = await self.db.scalars(statement=statement)
        return result.all()

    async def get_url_stats(self, user_id: UUID, url_id: UUID) -> URL | None:
        statment = select(URL).where(URL.user_id == user_id and URL.id == url_id)

        result = await self.db.scalar(statement=statment)
        return result