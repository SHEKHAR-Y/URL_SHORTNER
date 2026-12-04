from app.core.security import hash_password, verify_password
from app.schemas.auth import SigninRequest, LoginRequest

from app.repo.auth import AuthRepo

class AuthService():
    def __init__(self, db):
        self.db = db
        self.repo = AuthRepo(db)

    async def signin(self, data: SigninRequest):
        # check if the email already exists in the database
        if await self.repo.check_user_exists(data.email):
            raise ValueError("User already exists")

        # hash the password
        hashed_password = hash_password(data.password)

        # create a new user in the database


    async def login(self, data: LoginRequest):
        # check if the user exist in the database
        email = data.email

        # verify the password
        if verify_password(data.password):
            ...

        # return the user data if valid