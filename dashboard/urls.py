from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_home, name='home'),
    # Movies
    path('movies/', views.movie_list, name='movie_list'),
    path('movies/create/', views.movie_create, name='movie_create'),
    path('movies/<int:pk>/edit/', views.movie_edit, name='movie_edit'),
    path('movies/<int:pk>/delete/', views.movie_delete, name='movie_delete'),
    # Genres
    path('genres/', views.genre_list, name='genre_list'),
    path('genres/create/', views.genre_create, name='genre_create'),
    path('genres/<int:pk>/delete/', views.genre_delete, name='genre_delete'),
    # News
    path('news/', views.news_list, name='news_list'),
    path('news/create/', views.news_create, name='news_create'),
    path('news/<int:pk>/edit/', views.news_edit, name='news_edit'),
    path('news/<int:pk>/delete/', views.news_delete, name='news_delete'),
    # Ads
    path('ads/', views.ad_list, name='ad_list'),
    path('ads/create/', views.ad_create, name='ad_create'),
    path('ads/<int:pk>/edit/', views.ad_edit, name='ad_edit'),
    path('ads/<int:pk>/toggle/', views.ad_toggle, name='ad_toggle'),
    path('ads/<int:pk>/delete/', views.ad_delete, name='ad_delete'),
    # Users
    path('users/', views.user_list, name='user_list'),
    path('users/<int:pk>/toggle-admin/', views.user_toggle_admin, name='user_toggle_admin'),
    # Analytics
    path('analytics/', views.analytics_view, name='analytics'),
    # Persons
    path('persons/', views.person_list, name='person_list'),
    path('persons/create/', views.person_create, name='person_create'),
]
