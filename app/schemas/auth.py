from pydantic import BaseModel, EmailStr, Field

class LoginRequest(BaseModel):
    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(..., min_length=8, description="User's password")

class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str

class SigninRequest(BaseModel):
    name: str = Field(...,min_length=2, max_length=20, description="User's full name")
    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(..., min_length=8, max_length=16, description="User's password")