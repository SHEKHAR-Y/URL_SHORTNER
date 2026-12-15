from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime

from app.models.auth import User
from app.models.token import RefreshToken

class AuthRepo():
    def __init__(self, db: AsyncSession):
        self.db = db

    async def check_user_exists(self, email: str):
        # check if the user already exists in the database
        statement = select(User).where(User.email == email)
        result = await self.db.scalar(statement)

        return result


    async def create_user(self, email: str, hashed_password: str) -> User:
        # create a new user in the db
        new_user = User(email=email, password=hashed_password)
        self.db.add(new_user)
        
        return new_user

    async def get_user_by_id(self, user_id: UUID) -> User:
        statement = select(User).where(User.id == user_id)

        user = await self.db.scalar(statement=statement)
        return user

    async def store_refresh_token(self, token: str, family_id: UUID, expiry: datetime, user_id: UUID) -> RefreshToken:
        token = RefreshToken(
            family_id = family_id,
            user_id = user_id,
            expiry = expiry
        )

        self.db.add(token)
        await self.db.commit()
        await self.db.refresh(token)
        return token