from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.auth import User

class AuthRepo():
    def __init__(self, db: AsyncSession):
        self.db = db

    async def check_user_exists(self, email: str):
        # check if the user already exists in the database
        statement = select(User).where(User.email == email)

        result = await self.db.scalar(statement)

        return result


    async def create_user(self, email: str, hashed_password: str) -> User:
        # check if the user already exists in the database
        existing_user = await self.check_user_exists(email)
        if existing_user:
            return None
        
        # create a new user in the db
        new_user = User(email=email, password=hashed_password)
        self.db.add(new_user)
        await self.db.commit()
        await self.db.refresh(new_user)
        return new_user