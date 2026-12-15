import jwt
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
import uuid
from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from app.core.config import get_settings
from app.core.exception import UserNotAuthenticated
from fastapi.security import OAuth2PasswordBearer
from fastapi import Request

settings = get_settings()

class OAuth2PasswordBearerWithCookie(OAuth2PasswordBearer):
    async def __call__(self, request: Request) -> str | None:
        token = await super().__call__(request)
        if token is not None:
            return token

        token_cookie = request.cookies.get("access_token")
        if token_cookie is not None: 
            return token_cookie

        raise UserNotAuthenticated("login please")

oauth2_scheme = OAuth2PasswordBearerWithCookie(tokenUrl="/api/v1/login", auto_error=False)

password_hasher = PasswordHash.recommended()
def hash_password(password: str) -> str:
    """
    Hashes a password using the PasswordHash library.

    Args:
        password (str): The plain text password to be hashed.

    Returns:
        str: The hashed password.
    """
    return password_hasher.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifies a plain text password against a hashed password.

    Args:
        plain_password (str): The plain text password to verify.
        hashed_password (str): The hashed password to compare against.

    Returns:
        bool: True if the passwords match, False otherwise.
    """
    return password_hasher.verify(plain_password, hashed_password)

def create_access_token(subject: str, expires_delta: timedelta | None = None) -> str:
    now = datetime.now(timezone.utc)
    expire = now + (expires_delta or timedelta(minutes=settings.access_token_expire_minutes))

    to_encode = {
        "sub" : subject,
        "exp" : expire,
        "iat" : now,
        "jti" : str(uuid.uuid4())
    }
    encoded_jwt = jwt.encode(to_encode, key=settings.secrete_key, algorithm=settings.algorithm)
    return encoded_jwt

def decode_access_token(token: str) -> dict:
    try: 
        decoded_token_payload = jwt.decode(token, key=settings.secrete_key, algorithms=[settings.algorithm])
        return decoded_token_payload
    except ExpiredSignatureError:
        raise ExpiredSignatureError("Token has expired")
    except InvalidTokenError:
        raise InvalidTokenError("Invalid token")

def create_refresh_token(subject: str, expires_delta: timedelta | None = None) -> str:
    now = datetime.now(timezone.utc)
    expire = now + (expires_delta or timedelta(days=settings.refresh_token_expire_days))
    jti = str(uuid.uuid4())

    to_encode = {
        "sub": subject,
        "iat" : now,
        "exp" : expire,
        "jti" : jti,
        "type" : "refresh"
    }

    encoded_jwt = jwt.encode(to_encode, key=settings.secrete_key, algorithm=settings.algorithm)
    return encoded_jwt, expire, jti

def decode_refresh_token(token: str):
    try:
        decoded_refresh_token_payload = jwt.decode(token, key=settings.secrete_key, algorithms=settings.algorithms) 
        if decoded_refresh_token_payload["type"] != "refresh":
            raise ValueError("this is not a refresh token")
    except KeyError: # becuase if someone pass a access_token instead of refresh_token then it will not have a type key in the payload  
        raise ValueError("something went wrong")
    except ExpiredSignatureError:
        raise ExpiredSignatureError("Token has expired")
    except InvalidTokenError:
        raise InvalidTokenError("Invalid token")