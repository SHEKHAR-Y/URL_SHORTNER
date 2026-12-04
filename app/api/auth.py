from fastapi import APIRouter, Request, status, Depends

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.auth import LoginRequest, SigninRequest
from app.services.auth import AuthService

router = APIRouter()

@router.post("/signin", status_code=status.HTTP_200_OK)
async def signin(request: Request, signin_request: SigninRequest, db: AsyncSession = Depends(get_db)):
    ...

@router.post("/login", status_code=status.HTTP_200_OK)
async def login(request: Request, login_request: LoginRequest, db: AsyncSession = Depends(get_db)):
    ...


