from fastapi import APIRouter, Request, status, Depends, Response

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.auth import LoginRequest, SigninRequest
from app.services.auth import AuthService

from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter()

@router.post("/v1/signup", status_code=status.HTTP_201_CREATED)
async def signin(request: Request, signin_request: SigninRequest, db: AsyncSession = Depends(get_db)):
    auth_serivce = AuthService(db)
    result = await auth_serivce.signin(signin_request)

    return result

    

@router.post("/v1/login", status_code=status.HTTP_200_OK)
async def login(request: Request, response: Response, login_request: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    auth_service = AuthService(db)

    token = await auth_service.login(username=login_request.username, password=login_request.password)

    response.set_cookie(
            key="refresh_token",
            value=token.refresh_token,
            httponly=False, 
            secure=False, 
            samesite="lax",
            max_age=259200,      
            path="/refresh",   
        )
    
    response.set_cookie(
            key="access_token",
            value=token.access_token,
            httponly=False,
            secure=False,
            samesite="lax",
            max_age=900
        )
    
    return token


