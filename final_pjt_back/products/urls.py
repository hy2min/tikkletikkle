from django.urls import path
from . import views

urlpatterns = [
    path('deposits/save/', views.save_deposit_products),
    path('deposits/', views.deposit_products),
    path('deposits/<fin_prdt_cd>/', views.deposit_product_options),    
    path('savings/save/', views.save_saving_products),
    path('savings/', views.saving_products),
    path('savings/<fin_prdt_cd>/', views.saving_product_options),
    path('like/<product_type>/<int:product_id>/', views.toggle_like_product),
]
