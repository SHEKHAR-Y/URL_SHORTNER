from app.core.security import hash_password, verify_password
from app.schemas.auth import SigninRequest, LoginRequest

from app.repo.auth import AuthRepo
from app.core.security import create_access_token, create_refresh_token
from app.schemas.auth import LoginResponse

from app.core.exception import (InvalidCredentials,UserNotFound,UserNotAuthorized,UserAlreadyExist)
from app.core.exception_handler import db_exception_handler

class AuthService():
    def __init__(self, db):
        self.db = db
        self.repo = AuthRepo(db)

    async def signin(self, data: SigninRequest):
        # check if the email already exists in the database
        user = await self.repo.check_user_exists(data.email) 
        if user is not None:
            raise UserAlreadyExist("account with this email already exist")

        # hash the password
        hashed_password = hash_password(data.password)

        # create a new user in the database
        async with db_exception_handler(db=self.db):
            new_user = await self.repo.create_user(data.email, hashed_password)
            await self.db.commit()
            await self.db.refresh(new_user)
            return new_user

    async def login(self, username: str, password: str):
        # check if the user exist in the database
        email = username
        async with db_exception_handler(db=self.db):
            user = await self.repo.check_user_exists(email)

        if user is None:
            raise InvalidCredentials("invalid credentials")

        hashed_password = user.password 

        # verify the password
        if not verify_password(password, hashed_password):
            # raise expetion for invalid password
            raise InvalidCredentials("invalid credentials")

        # create the access token and refresh token and return them to the user
        subject = str(user.id)
        access_token = create_access_token(subject)
        refresh_token, expiry, family_id = create_refresh_token(subject)

        # store the refresh token in db for the token 
        async with db_exception_handler(db=self.db):
            await self.repo.store_refresh_token(refresh_token, family_id, expiry, user.id)

        # return the tokens 
        return LoginResponse(
            access_token=access_token,
            refresh_token=refresh_token
        )
