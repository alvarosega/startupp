from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from uuid import UUID

class CustomerRegisterSchema(BaseModel):
    email: EmailStr
    phone: str = Field(..., max_length=20)
    country_code: str = Field('BO', max_length=3)
    password: str = Field(..., min_length=8)
    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    terms_accepted: bool

    @field_validator('terms_accepted')
    @classmethod
    def validate_terms(cls, value: bool) -> bool:
        if not value:
            raise ValueError("Debe aceptar los términos y condiciones para registrarse.")
        return value

class DriverRegisterSchema(CustomerRegisterSchema):
    ci_number: str = Field(..., min_length=5, max_length=20)

class UserResponseSchema(BaseModel):
    id: UUID
    email: EmailStr
    phone: str
    first_name: str
    last_name: str
    role: str
    is_active: bool

class AuthResponseSchema(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"
    user: UserResponseSchema
    driver_status: Optional[str] = None