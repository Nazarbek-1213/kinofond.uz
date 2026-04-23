from django.urls import path
from . import views

app_name = 'analytics'

urlpatterns = [
    path('play/<int:movie_id>/', views.track_play, name='track_play'),
    path('ad-click/<int:ad_id>/', views.track_ad_click, name='track_ad_click'),
]
