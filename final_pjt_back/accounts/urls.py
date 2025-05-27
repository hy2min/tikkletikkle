from django.urls import path
from .views import (
    ProfileView,
    CheckUsernameView,
    CheckNicknameView,
    ChangeNicknameView,
    social_login_redirect_view
)
from . import views

urlpatterns = [

    path('profile/', ProfileView.as_view()),  
    path('profile/like/', views.liked_products),
    path('check-username/', CheckUsernameView.as_view()),
    path('check-nickname/', CheckNicknameView.as_view()),
    path('change-nickname/', ChangeNicknameView.as_view()),
    path('social/login/redirect/',social_login_redirect_view ),

]
