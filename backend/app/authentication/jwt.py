import uuid
from datetime import datetime, timedelta, timezone
import jwt
from django.conf import settings
from app.authentication.models import User, UserRole

ALGORITHM = "HS256"

def create_access_token(user: User) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "user_id": str(user.id),
        "role": user.role,
        "token_version": user.token_version,
        "type": "access",
        "exp": now + timedelta(seconds=settings.JWT_ACCESS_TOKEN_LIFETIME),
        "iat": now,
        "jti": str(uuid.uuid4())
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token(user: User) -> str:
    now = datetime.now(timezone.utc)
    
    # Expiración según rol
    if user.role in [UserRole.ADMIN, UserRole.SUPER_ADMIN]:
        lifetime = settings.JWT_REFRESH_TOKEN_ADMIN
    else:
        lifetime = settings.JWT_REFRESH_TOKEN_CUSTOMER

    payload = {
        "user_id": str(user.id),
        "token_version": user.token_version,
        "type": "refresh",
        "exp": now + timedelta(seconds=lifetime),
        "iat": now,
        "jti": str(uuid.uuid4())
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=ALGORITHM)

def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise ValueError("El token ha expirado.")
    except jwt.InvalidTokenError:
        raise ValueError("Token inválido.")