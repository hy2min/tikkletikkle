# accounts/adapters.py
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.utils.crypto import get_random_string
from accounts.models import User

class CustomSocialAccountAdapter(DefaultSocialAccountAdapter):
    def save_user(self, request, sociallogin, form=None):
        user = sociallogin.user

        # 기본 정보 가져오기
        extra_data = sociallogin.account.extra_data
        nickname = (
            extra_data.get('nickname') or
            extra_data.get('name') or
            extra_data.get('properties', {}).get('nickname') or
            get_random_string(8)
        )
        if not user.email:
            user.email = f"{get_random_string(10)}@example.com"
            
        # 중복된 nickname이 있으면 숫자 붙이기
        original = nickname
        i = 1
        while User.objects.filter(nickname=nickname).exists():
            nickname = f"{original}_{i}"
            i += 1

        user.nickname = nickname
        user.email = user.email or extra_data.get('email', '')
        user.username = user.username or get_random_string(10)

        user.save()
        sociallogin.save(request)
        return user
