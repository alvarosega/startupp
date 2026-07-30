import dramatiq
from django.core.mail import send_mail
from django.conf import settings

@dramatiq.actor
def send_otp_email_task(email: str, otp_code: str) -> None:
    subject = "Código de Recuperación de Contraseña"
    message = f"Su código de verificación es: {otp_code}. Válido por 10 minutos."
    
    send_mail(
        subject=subject,
        message=message,
        from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@marketplace.com'),
        recipient_list=[email],
        fail_silently=False,
    )