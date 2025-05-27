from django.urls import path
from . import views

urlpatterns = [
    path("candles/", views.candle),
    path("companies/", views.companies),
]
