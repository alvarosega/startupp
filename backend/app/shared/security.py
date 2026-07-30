from ninja.security import HttpBearer
from django.core.cache import cache
from app.authentication.jwt import decode_token
from app.authentication.selectors import UserSelector

class JWTAuth(HttpBearer):
    def authenticate(self, request, token: str):
        try:
            payload = decode_token(token)
            
            if payload.get("type") != "access":
                return None
                
            jti = payload.get("jti")
            if cache.get(f"blacklist:jti:{jti}"):
                return None  # Token revocado individualmente

            user = UserSelector.get_by_id(payload.get("user_id"))
            if not user or not user.is_active:
                return None

            # Validar si hubo invalidación global de sesiones
            if payload.get("token_version") != user.token_version:
                return None

            request.user = user
            return payload
        except ValueError:
            return None