import random
from datetime import datetime, timezone
from django.contrib.auth.hashers import make_password, check_password
from django.core.exceptions import ValidationError
from django.core.cache import cache
from app.authentication.models import User, UserRole
from app.authentication.selectors import UserSelector
from app.authentication.schemas import UserRegisterSchema

class AuthService:
    @staticmethod
    def register_user(data: UserRegisterSchema) -> User:
        if UserSelector.get_by_email(data.email):
            raise ValidationError("El correo electrónico ya está registrado.")
        if UserSelector.get_by_phone(data.phone):
            raise ValidationError("El número de teléfono ya está registrado.")

        user = User.objects.create(
            email=data.email,
            phone=data.phone,
            country_code=data.country_code,
            password=make_password(data.password),
            first_name=data.first_name,
            last_name=data.last_name,
            role=data.role
        )
        return user

    @staticmethod
    def authenticate_user(email: str, password: str, target_role: str) -> User:
        user = UserSelector.get_by_email(email)
        if not user or not check_password(password, user.password):
            raise ValidationError("Credenciales inválidas.")
        
        if not user.is_active:
            raise ValidationError("La cuenta se encuentra desactivada.")
            
        if user.role != target_role and user.role != UserRole.SUPER_ADMIN:
            raise ValidationError("No tiene permisos para acceder a este portal.")

        user.last_login_at = datetime.now(timezone.utc)
        user.save(update_fields=['last_login_at'])
        return user

    @staticmethod
    def generate_reset_otp(email: str) -> str:
        user = UserSelector.get_by_email(email)
        if not user:
            raise ValidationError("Usuario no encontrado.")

        otp_code = f"{random.randint(100000, 999999)}"
        cache_key = f"otp:reset_password:{user.id}"
        cache.set(cache_key, otp_code, timeout=600)
        return otp_code

    @staticmethod
    def reset_password_with_otp(email: str, otp_code: str, new_password: str) -> None:
        user = UserSelector.get_by_email(email)
        if not user:
            raise ValidationError("Usuario no encontrado.")

        cache_key = f"otp:reset_password:{user.id}"
        stored_otp = cache.get(cache_key)

        if not stored_otp or stored_otp != otp_code:
            raise ValidationError("El código OTP es inválido o ha expirado.")

        user.password = make_password(new_password)
        user.token_version += 1
        user.save(update_fields=['password', 'token_version'])
        cache.delete(cache_key)

    @staticmethod
    def invalidate_all_sessions(user: User) -> None:
        user.token_version += 1
        user.save(update_fields=['token_version'])