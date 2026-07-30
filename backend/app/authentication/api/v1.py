from datetime import datetime, timezone
from django.contrib.auth.hashers import make_password
from django.core.exceptions import ValidationError
from django.db import transaction

from app.authentication.models import User, UserRole
from app.authentication.selectors import UserSelector
from app.authentication.schemas import CustomerRegisterSchema, DriverRegisterSchema
from app.authentication.jwt import create_access_token, create_refresh_token

# Versión vigente de términos y condiciones
CURRENT_TERMS_VERSION = "1.0"

class AuthService:
    @staticmethod
    def _validate_common_registration(email: str, phone: str, terms_accepted: bool) -> None:
        if not terms_accepted:
            raise ValidationError("Debe aceptar los términos y condiciones.")
        if UserSelector.get_by_email(email):
            raise ValidationError("El correo electrónico ya está registrado.")
        if UserSelector.get_by_phone(phone):
            raise ValidationError("El número de teléfono ya está registrado.")

    @staticmethod
    @transaction.atomic
    def register_customer(data: CustomerRegisterSchema) -> dict:
        AuthService._validate_common_registration(data.email, data.phone, data.terms_accepted)

        now = datetime.now(timezone.utc)
        user = User.objects.create(
            email=data.email,
            phone=data.phone,
            country_code=data.country_code,
            password=make_password(data.password),
            first_name=data.first_name,
            last_name=data.last_name,
            role=UserRole.CUSTOMER,
            is_active=True,
            terms_accepted_at=now,
            terms_version=CURRENT_TERMS_VERSION
        )

        access_token = create_access_token(user)
        refresh_token = create_refresh_token(user)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "Bearer",
            "user": user,
            "driver_status": None
        }

    @staticmethod
    @transaction.atomic
    def register_driver(data: DriverRegisterSchema) -> dict:
        AuthService._validate_common_registration(data.email, data.phone, data.terms_accepted)

        # Importación tardía para evitar acoplamiento circular con el módulo shipping
        # NOTA: ShippingService debe exponer .is_ci_available() y .create_driver_profile()
        try:
            from app.shipping.services import ShippingService
            if not ShippingService.is_ci_available(data.ci_number):
                raise ValidationError("El número de documento (CI) ya está registrado.")
        except ImportError:
            # Fallback temporal si el módulo shipping aún no ha sido creado
            ShippingService = None

        now = datetime.now(timezone.utc)
        user = User.objects.create(
            email=data.email,
            phone=data.phone,
            country_code=data.country_code,
            password=make_password(data.password),
            first_name=data.first_name,
            last_name=data.last_name,
            role=UserRole.DRIVER,
            is_active=True,
            terms_accepted_at=now,
            terms_version=CURRENT_TERMS_VERSION
        )

        driver_status = "PENDING_APPROVAL"
        if ShippingService:
            ShippingService.create_driver_profile(user_id=user.id, ci_number=data.ci_number)

        access_token = create_access_token(user)
        refresh_token = create_refresh_token(user)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "Bearer",
            "user": user,
            "driver_status": driver_status
        }