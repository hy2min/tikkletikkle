from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Profile

class UserAdmin(BaseUserAdmin):
    model = User
    list_display = ('username', 'email', 'nickname', 'is_staff', 'is_active')

class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'risk_type', 'preferred_bank', 'age', 'asset', 'salary')
    readonly_fields = ('user', 'risk_type', 'preferred_bank', 'age', 'asset', 'salary')

admin.site.register(User, UserAdmin)
admin.site.register(Profile, ProfileAdmin)
