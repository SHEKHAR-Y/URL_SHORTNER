from fastapi import Request, status
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from sqlalchemy.exc import IntegrityError, SQLAlchemyError, OperationalError
from sqlalchemy.ext.asyncio import AsyncSession


from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.exception import (UserNotFound, InvalidCredentials, UserNotAuthorized, UserAlreadyExist, UserNotAuthenticated, URLNotFoundOrExpired, DatabaseUnavailable)



async def usernotfound(req: Request, exc: UserNotFound):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"error": exc.message}
    )

async def invalidcredential(req: Request, exc: InvalidCredentials):
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content={"error": exc.message}
    )

async def user_not_authenticated(req: Request, exc: UserNotAuthenticated):
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content={"error": exc.message}
    )

async def usernotauthorized(req: Request, exc: UserNotAuthorized):
    return JSONResponse(
        status_code=status.HTTP_403_FORBIDDEN,
        content={"error": exc.message}
    )

async def useralreadyexist(req: Request, exc: UserAlreadyExist):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"error": exc.message}
    )

async def validation_exception_handler(request: Request, exception: RequestValidationError):
    # give the validation error response instead of crash
    errors = exception.errors()
    for error in errors:
        for error in errors:
            if "ctx" in error and "error" in error["ctx"]:
                error["ctx"]["error"] = str(error["ctx"]["error"])
            if "input" in error and isinstance(error["input"], bytes):
                error["input"] = error["input"].decode("utf-8", errors="replace")

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={"error": exception.errors()}         
    )

async def http_exception_handler(req: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"error": exc.detail}
    )

async def url_not_found_or_expired(req: Request, exc: URLNotFoundOrExpired):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"error": exc.message}
    )

async def database_unavailable(req: Request, exc: DatabaseUnavailable):
    return JSONResponse(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        content={"error": exc.message}
    )

@asynccontextmanager
async def db_exception_handler(db: AsyncSession):
    try:
        yield
    except IntegrityError:
        await db.rollback()
    except OperationalError as e:
        await db.rollback()
        raise DatabaseUnavailable("database not available at current moment try again") from e
    except SQLAlchemyError as e:
        await db.rollback()
