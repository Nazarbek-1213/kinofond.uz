from django.urls import path
from . import views

app_name = 'public_site'

urlpatterns = [
    path('', views.home, name='home'),
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('movie/<int:pk>/favorite/', views.toggle_favorite, name='toggle_favorite'),
    path('genres/', views.genres_list, name='genres'),
    path('genre/<slug:slug>/', views.genre_movies, name='genre_movies'),
    path('search/', views.search, name='search'),
    path('favorites/', views.favorites, name='favorites'),
    path('news/', views.news_list, name='news_list'),
    path('news/<int:pk>/', views.news_detail, name='news_detail'),
    path('auth/register/', views.register, name='register'),
    path('auth/login/', views.login_view, name='login'),
    path('auth/logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
]
