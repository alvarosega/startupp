from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from uuid import UUID

class UserRegisterSchema(BaseModel):
    email: EmailStr
    phone: str = Field(..., max_length=20)
    country_code: str = Field('BO', max_length=3)
    password: str = Field(..., min_length=8)
    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    role: str = Field('CUSTOMER')

class LoginSchema(BaseModel):
    email: EmailStr
    password: str

class TokenResponseSchema(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"

class RefreshTokenSchema(BaseModel):
    refresh_token: str

class CompleteProfileOAuthSchema(BaseModel):
    phone: str
    first_name: str
    last_name: str

class RequestResetPasswordSchema(BaseModel):
    email: EmailStr

class VerifyOTPResetPasswordSchema(BaseModel):
    email: EmailStr
    otp_code: str = Field(..., min_length=6, max_length=6)
    new_password: str = Field(..., min_length=8)

class UserResponseSchema(BaseModel):
    id: UUID
    email: EmailStr
    phone: str
    first_name: str
    last_name: str
    role: str
    is_active: bool