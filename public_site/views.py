from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from core.models import Movie, Genre, News, Ad, Rating, Favorite, User
from core.forms import RegisterForm, LoginForm, RatingForm
from analytics.views import track_event


def home(request):
    trending = Movie.objects.filter(status='published').order_by('-views_count')[:8]
    latest = Movie.objects.filter(status='published').order_by('-created_at')[:8]
    genres = Genre.objects.all()
    top_ad = Ad.objects.filter(position='home_top', is_active=True).first()
    bottom_ad = Ad.objects.filter(position='home_bottom', is_active=True).first()
    latest_news = News.objects.filter(is_published=True).order_by('-created_at')[:3]
    return render(request, 'public_site/home.html', {
        'trending': trending,
        'latest': latest,
        'genres': genres,
        'top_ad': top_ad,
        'bottom_ad': bottom_ad,
        'latest_news': latest_news,
    })


def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk, status='published')
    track_event(request, 'view', movie_id=pk)
    movie.views_count += 1
    movie.save(update_fields=['views_count'])

    user_rating = None
    is_favorite = False
    if request.user.is_authenticated:
        user_rating = Rating.objects.filter(user=request.user, movie=movie).first()
        is_favorite = Favorite.objects.filter(user=request.user, movie=movie).exists()

    related = Movie.objects.filter(status='published', genres__in=movie.genres.all()).exclude(pk=pk).distinct()[:6]
    directors = movie.movie_persons.filter(role='director').select_related('person')
    actors = movie.movie_persons.filter(role='actor').select_related('person')[:10]
    player_ad = Ad.objects.filter(position='player', is_active=True).first()

    if request.method == 'POST' and request.user.is_authenticated:
        rating_val = request.POST.get('rating')
        if rating_val:
            Rating.objects.update_or_create(
                user=request.user, movie=movie,
                defaults={'rating': int(rating_val)}
            )
            messages.success(request, 'Reyting saqlandi!')
            return redirect('public_site:movie_detail', pk=pk)

    return render(request, 'public_site/movie_detail.html', {
        'movie': movie,
        'user_rating': user_rating,
        'is_favorite': is_favorite,
        'related': related,
        'directors': directors,
        'actors': actors,
        'player_ad': player_ad,
    })


def genre_movies(request, slug):
    genre = get_object_or_404(Genre, slug=slug)
    movies = Movie.objects.filter(status='published', genres=genre).order_by('-created_at')
    return render(request, 'public_site/genre.html', {'genre': genre, 'movies': movies})


def genres_list(request):
    genres = Genre.objects.all()
    return render(request, 'public_site/genres.html', {'genres': genres})


def search(request):
    q = request.GET.get('q', '').strip()
    movies = Movie.objects.none()
    if q:
        movies = Movie.objects.filter(
            status='published'
        ).filter(
            Q(title__icontains=q) | Q(description__icontains=q)
        )
    return render(request, 'public_site/search.html', {'movies': movies, 'query': q})


@login_required
def favorites(request):
    favs = Favorite.objects.filter(user=request.user).select_related('movie').order_by('-created_at')
    return render(request, 'public_site/favorites.html', {'favorites': favs})


@login_required
@require_POST
def toggle_favorite(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    fav, created = Favorite.objects.get_or_create(user=request.user, movie=movie)
    if not created:
        fav.delete()
        return JsonResponse({'status': 'removed'})
    return JsonResponse({'status': 'added'})


def news_list(request):
    news = News.objects.filter(is_published=True).order_by('-created_at')
    return render(request, 'public_site/news_list.html', {'news': news})


def news_detail(request, pk):
    item = get_object_or_404(News, pk=pk, is_published=True)
    related = News.objects.filter(is_published=True).exclude(pk=pk).order_by('-created_at')[:4]
    return render(request, 'public_site/news_detail.html', {'item': item, 'related': related})


def register(request):
    if request.user.is_authenticated:
        return redirect('public_site:home')
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f"Xush kelibsiz, {user.username}!")
        return redirect('public_site:home')
    return render(request, 'registration/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('public_site:home')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect(request.GET.get('next', 'public_site:home'))
    return render(request, 'registration/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('public_site:home')


@login_required
def profile(request):
    user_ratings = Rating.objects.filter(user=request.user).select_related('movie')
    user_favs = Favorite.objects.filter(user=request.user).select_related('movie')
    return render(request, 'public_site/profile.html', {
        'user_ratings': user_ratings,
        'user_favs': user_favs,
    })
