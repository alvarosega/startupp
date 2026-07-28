from typing import Optional
from uuid import UUID
from app.authentication.models import User, SocialAccount

class UserSelector:
    @staticmethod
    def get_by_id(user_id: UUID) -> Optional[User]:
        return User.objects.filter(id=user_id, is_active=True).first()

    @staticmethod
    def get_by_email(email: str) -> Optional[User]:
        return User.objects.filter(email=email).first()

    @staticmethod
    def get_by_phone(phone: str) -> Optional[User]:
        return User.objects.filter(phone=phone).first()

    @staticmethod
    def get_social_account(provider: str, provider_user_id: str) -> Optional[SocialAccount]:
        return SocialAccount.objects.select_related('user').filter(
            provider_name=provider,
            provider_user_id=provider_user_id
        ).first()