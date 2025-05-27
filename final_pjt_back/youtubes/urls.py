from django.urls import path
from .views import YoutubeListCreateView, YoutubeDeleteView

urlpatterns = [
    path('', YoutubeListCreateView.as_view()),             
    path('save/', YoutubeListCreateView.as_view()),      
    path('<str:videoid>/', YoutubeDeleteView.as_view()),   
]
