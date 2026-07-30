from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from app.shared.utils.uuid import generate_uuid7

class UserRole(models.TextChoices):
    CUSTOMER = 'CUSTOMER', 'Customer'
    DRIVER = 'DRIVER', 'Driver'
    ADMIN = 'ADMIN', 'Admin'
    SUPER_ADMIN = 'SUPER_ADMIN', 'Super Admin'

class SocialProvider(models.TextChoices):
    GOOGLE = 'GOOGLE', 'Google'
    APPLE = 'APPLE', 'Apple'

class User(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(primary_key=True, default=generate_uuid7, editable=False)
    email = models.EmailField(unique=True, db_index=True)
    phone = models.CharField(max_length=20, unique=True, db_index=True)
    country_code = models.CharField(max_length=3, default='BO')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    
    role = models.CharField(max_length=20, choices=UserRole.choices, default=UserRole.CUSTOMER)
    is_active = models.BooleanField(default=True)
    is_email_verified = models.BooleanField(default=False)
    is_phone_verified = models.BooleanField(default=False)
    needs_password_change = models.BooleanField(default=False)
    
    # Trazabilidad legal de Términos y Condiciones
    terms_accepted_at = models.DateTimeField(null=True, blank=True)
    terms_version = models.CharField(max_length=10, null=True, blank=True)
    
    mfa_secret = models.CharField(max_length=32, null=True, blank=True)
    permissions = models.JSONField(null=True, blank=True)
    token_version = models.IntegerField(default=1)
    
    last_login_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['phone', 'first_name', 'last_name']

    class Meta:
        db_table = 'users'

class SocialAccount(models.Model):
    id = models.UUIDField(primary_key=True, default=generate_uuid7, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='social_accounts')
    provider_name = models.CharField(max_length=20, choices=SocialProvider.choices)
    provider_user_id = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'social_accounts'
        unique_together = ('provider_name', 'provider_user_id')