from ninja import Router
from django.core.exceptions import ValidationError
from app.authentication.schemas import (
    UserRegisterSchema,
    LoginSchema,
    UserResponseSchema,
    RequestResetPasswordSchema,
    VerifyOTPResetPasswordSchema
)
from app.authentication.services import AuthService

router = Router(tags=["Authentication"])

@router.post("/register", response={201: UserResponseSchema, 400: dict})
def register(request, payload: UserRegisterSchema):
    try:
        user = AuthService.register_user(payload)
        return 201, user
    except ValidationError as e:
        return 400, {"message": str(e.message)}

@router.post("/login/customer", response={200: dict, 400: dict})
def login_customer(request, payload: LoginSchema):
    try:
        user = AuthService.authenticate_user(payload.email, payload.password, target_role="CUSTOMER")
        return 200, {"message": "Autenticación exitosa", "user_id": str(user.id)}
    except ValidationError as e:
        return 400, {"message": str(e.message)}

@router.post("/password/reset-request", response={200: dict, 400: dict})
def request_reset_password(request, payload: RequestResetPasswordSchema):
    try:
        AuthService.generate_reset_otp(payload.email)
        return 200, {"message": "Código OTP enviado al correo electrónico."}
    except ValidationError as e:
        return 400, {"message": str(e.message)}

@router.post("/password/reset-verify", response={200: dict, 400: dict})
def verify_reset_password(request, payload: VerifyOTPResetPasswordSchema):
    try:
        AuthService.reset_password_with_otp(payload.email, payload.otp_code, payload.new_password)
        return 200, {"message": "Contraseña actualizada exitosamente. Inicie sesión nuevamente."}
    except ValidationError as e:
        return 400, {"message": str(e.message)}