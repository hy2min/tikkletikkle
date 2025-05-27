# accounts/serializers.py
from dj_rest_auth.serializers import LoginSerializer
from dj_rest_auth.registration.serializers import RegisterSerializer
from rest_framework import serializers
from .models import User
from .models import Profile

class CustomRegisterSerializer(RegisterSerializer):
    nickname = serializers.CharField(required=True)

    def get_cleaned_data(self):
        data = super().get_cleaned_data()
        data['nickname'] = self.validated_data.get('nickname')
        return data
    
    def save(self,request):
        user=super().save(request)
        user.nickname=self.validated_data.get('nickname')
        user.save()
        return user
    
class CustomUserDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            'id',
            'username',
            'nickname',
        )
        read_only_fields = ('id', 'username',)

class ProfileSerializer(serializers.ModelSerializer):
    user = CustomUserDetailsSerializer(read_only=True)

    class Meta:
        model = Profile
        fields ='__all__'

