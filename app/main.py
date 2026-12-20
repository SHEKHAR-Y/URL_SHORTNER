from fastapi import FastAPI, Request, status

from app.api.url.reduce import router as reduce_url_router
from app.api.auth.auth import router as auth_router
from app.api.url.redirect import router as redirect_router
from app.api.stats.url import router as stats_router

from app.core.exception import (UserNotAuthorized, InvalidCredentials, UserNotFound, UserAlreadyExist, UserNotAuthenticated, URLNotFoundOrExpired)
from app.core.exception_handler import (usernotfound, usernotauthorized, invalidcredential, useralreadyexist, validation_exception_handler, http_exception_handler, user_not_authenticated, URLNotFoundOrExpired)

from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPExceptions

app = FastAPI()

app.include_router(reduce_url_router, prefix="/api", tags=["URL Shortener"])
app.include_router(auth_router, prefix="/api", tags=["Authentication"])
app.include_router(redirect_router, tags=["Redirect"])
app.include_router(stats_router, tags=["Stats"])

app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(StarletteHTTPExceptions, http_exception_handler)
app.add_exception_handler(UserNotFound, usernotfound)
app.add_exception_handler(UserNotAuthenticated, user_not_authenticated)
app.add_exception_handler(UserNotAuthorized, usernotauthorized)
app.add_exception_handler(InvalidCredentials, invalidcredential)
app.add_exception_handler(UserAlreadyExist, useralreadyexist)
app.add_exception_handler(URLNotFoundOrExpired, URLNotFoundOrExpired)



@app.get("/status")

async def get_status():
    return {"status": "ok"}