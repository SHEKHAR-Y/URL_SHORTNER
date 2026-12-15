from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.auth import User
from app.models.link import URL
from app.repo.link import URL_Repo
from app.core.exception import URLNotFoundOrExpired
from app.core.exception_handler import db_exception_handler

class URL_Service():
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = URL_Repo(self.db)

    async def shorten_url_service(self, original_url: str, current_user: User) -> URL | None:
        user_id = current_user.id

        data = URL(
            user_id = user_id,
            original = original_url,
        )
        async with db_exception_handler(db=self.db):
            result = await self.repo.store_url(data=data)
            await self.db.commit()
            await self.db.refresh(data)

        if result is None:
            return None
        else: return result

    async def get_original_url(self, url_id: str) -> str:
        # check if the id exist 
        async with db_exception_handler(db=self.db):
            url = await self.repo.check_url(UUID(url_id))
            if url is not None:
                # if exist then increment the click_count 
                await self.repo.increment_click_count(url_id=UUID(url_id))

                # return the original url 
                original_url = url.original
                return original_url
            else:
                # raise no url found exception 
                raise URLNotFoundOrExpired("the user is expired or does not exist")