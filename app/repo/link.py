from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from app.models.link import URL
from uuid import UUID

class URL_Repo():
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