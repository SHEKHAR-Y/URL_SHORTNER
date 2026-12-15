from fastapi import Depends, Request
from app.core.exception import UserNotAuthenticated, UserNotFound
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.security import oauth2_scheme
from app.models.auth import User
from app.core.security import decode_access_token 
import uuid
from app.repo.auth import AuthRepo

async def get_current_user(token=Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)) -> User:
    # decode the token
    payload = decode_access_token(token)

    user_id = uuid.UUID(payload["sub"])
    # check if the user exist or not
    repo = AuthRepo(db)
    user = await repo.get_user_by_id(user_id)

    if user is None:
        raise UserNotFound("user not found try again")

    return user    