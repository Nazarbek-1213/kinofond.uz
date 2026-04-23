from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Sum
from django.db.models.functions import TruncDate
from django.utils import timezone
from datetime import timedelta
import json

from core.models import Movie, Genre, Person, MoviePerson, MovieGenre, User, News, Ad, Rating, Favorite
from core.forms import MovieForm, NewsForm, AdForm, PersonForm
from analytics.models import AnalyticsEvent


def admin_required(view_func):
    @login_required
    def wrapper(request, *args, **kwargs):
        if not request.user.is_admin_user():
            from django.http import HttpResponseForbidden
            return HttpResponseForbidden("Ruxsat yo'q!")
        return view_func(request, *args, **kwargs)
    return wrapper


@admin_required
def dashboard_home(request):
    total_users = User.objects.count()
    total_movies = Movie.objects.filter(status='published').count()
    total_views = Movie.objects.aggregate(total=Sum('views_count'))['total'] or 0
    total_news = News.objects.filter(is_published=True).count()

    # Daily views (last 14 days)
    days_ago = timezone.now() - timedelta(days=14)
    daily_views = (
        AnalyticsEvent.objects
        .filter(event_type='view', created_at__gte=days_ago)
        .annotate(date=TruncDate('created_at'))
        .values('date')
        .annotate(count=Count('id'))
        .order_by('date')
    )
    chart_labels = [str(d['date']) for d in daily_views]
    chart_data = [d['count'] for d in daily_views]

    top_movies = Movie.objects.filter(status='published').order_by('-views_count')[:5]
    recent_users = User.objects.order_by('-date_joined')[:5]

    return render(request, 'dashboard/home.html', {
        'total_users': total_users,
        'total_movies': total_movies,
        'total_views': total_views,
        'total_news': total_news,
        'chart_labels': json.dumps(chart_labels),
        'chart_data': json.dumps(chart_data),
        'top_movies': top_movies,
        'recent_users': recent_users,
    })


# --- MOVIES ---
@admin_required
def movie_list(request):
    movies = Movie.objects.all().order_by('-created_at')
    return render(request, 'dashboard/movies/list.html', {'movies': movies})


@admin_required
def movie_create(request):
    form = MovieForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        movie = form.save()
        genre_ids = form.cleaned_data.get('genre_ids')
        if genre_ids:
            for genre in genre_ids:
                MovieGenre.objects.create(movie=movie, genre=genre)
        messages.success(request, 'Film muvaffaqiyatli qo\'shildi!')
        return redirect('dashboard:movie_list')
    genres = Genre.objects.all()
    return render(request, 'dashboard/movies/form.html', {'form': form, 'genres': genres, 'title': 'Film qo\'shish'})


@admin_required
def movie_edit(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    selected_genres = list(movie.genres.all())
    form = MovieForm(request.POST or None, request.FILES or None, instance=movie)
    if form.is_valid():
        movie = form.save()
        MovieGenre.objects.filter(movie=movie).delete()
        genre_ids = form.cleaned_data.get('genre_ids')
        if genre_ids:
            for genre in genre_ids:
                MovieGenre.objects.create(movie=movie, genre=genre)
        messages.success(request, 'Film yangilandi!')
        return redirect('dashboard:movie_list')
    genres = Genre.objects.all()
    return render(request, 'dashboard/movies/form.html', {
        'form': form, 'genres': genres,
        'title': 'Film tahrirlash', 'movie': movie,
        'selected_genres': selected_genres,
    })


@admin_required
def movie_delete(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        movie.delete()
        messages.success(request, 'Film o\'chirildi!')
    return redirect('dashboard:movie_list')


# --- GENRES ---
@admin_required
def genre_list(request):
    genres = Genre.objects.annotate(movie_count=Count('movie')).order_by('name')
    return render(request, 'dashboard/genres/list.html', {'genres': genres})


@admin_required
def genre_create(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        slug = request.POST.get('slug', '').strip()
        if name and slug:
            Genre.objects.get_or_create(name=name, defaults={'slug': slug})
            messages.success(request, 'Janr qo\'shildi!')
        return redirect('dashboard:genre_list')
    return render(request, 'dashboard/genres/form.html')


@admin_required
def genre_delete(request, pk):
    genre = get_object_or_404(Genre, pk=pk)
    if request.method == 'POST':
        genre.delete()
        messages.success(request, 'Janr o\'chirildi!')
    return redirect('dashboard:genre_list')


# --- NEWS ---
@admin_required
def news_list(request):
    news = News.objects.all().order_by('-created_at')
    return render(request, 'dashboard/news/list.html', {'news': news})


@admin_required
def news_create(request):
    form = NewsForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Yangilik qo\'shildi!')
        return redirect('dashboard:news_list')
    return render(request, 'dashboard/news/form.html', {'form': form, 'title': 'Yangilik qo\'shish'})


@admin_required
def news_edit(request, pk):
    news = get_object_or_404(News, pk=pk)
    form = NewsForm(request.POST or None, request.FILES or None, instance=news)
    if form.is_valid():
        form.save()
        messages.success(request, 'Yangilik yangilandi!')
        return redirect('dashboard:news_list')
    return render(request, 'dashboard/news/form.html', {'form': form, 'title': 'Yangilik tahrirlash'})


@admin_required
def news_delete(request, pk):
    news = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        news.delete()
        messages.success(request, 'Yangilik o\'chirildi!')
    return redirect('dashboard:news_list')


# --- ADS ---
@admin_required
def ad_list(request):
    ads = Ad.objects.all().order_by('-created_at')
    return render(request, 'dashboard/ads/list.html', {'ads': ads})


@admin_required
def ad_create(request):
    form = AdForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Reklama qo\'shildi!')
        return redirect('dashboard:ad_list')
    return render(request, 'dashboard/ads/form.html', {'form': form, 'title': 'Reklama qo\'shish'})


@admin_required
def ad_edit(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    form = AdForm(request.POST or None, request.FILES or None, instance=ad)
    if form.is_valid():
        form.save()
        messages.success(request, 'Reklama yangilandi!')
        return redirect('dashboard:ad_list')
    return render(request, 'dashboard/ads/form.html', {'form': form, 'title': 'Reklama tahrirlash'})


@admin_required
def ad_toggle(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    ad.is_active = not ad.is_active
    ad.save()
    return redirect('dashboard:ad_list')


@admin_required
def ad_delete(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    if request.method == 'POST':
        ad.delete()
    return redirect('dashboard:ad_list')


# --- USERS ---
@admin_required
def user_list(request):
    role = request.GET.get('role', '')
    users = User.objects.all().order_by('-date_joined')
    if role:
        users = users.filter(role=role)
    return render(request, 'dashboard/users/list.html', {'users': users, 'role_filter': role})


@admin_required
def user_toggle_admin(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        if user.role == 'admin':
            user.role = 'user'
        else:
            user.role = 'admin'
        user.save()
        messages.success(request, f'{user.username} roli o\'zgartirildi!')
    return redirect('dashboard:user_list')


# --- ANALYTICS ---
@admin_required
def analytics_view(request):
    from_date = request.GET.get('from_date')
    to_date = request.GET.get('to_date')
    movie_id = request.GET.get('movie_id')

    events = AnalyticsEvent.objects.all()
    if from_date:
        events = events.filter(created_at__date__gte=from_date)
    if to_date:
        events = events.filter(created_at__date__lte=to_date)
    if movie_id:
        events = events.filter(movie_id=movie_id)

    total_views = events.filter(event_type='view').count()
    total_plays = events.filter(event_type='play').count()
    total_ad_clicks = events.filter(event_type='ad_click').count()

    # Daily trend (last 30 days)
    days_ago = timezone.now() - timedelta(days=30)
    daily = (
        AnalyticsEvent.objects
        .filter(created_at__gte=days_ago, event_type='view')
        .annotate(date=TruncDate('created_at'))
        .values('date')
        .annotate(count=Count('id'))
        .order_by('date')
    )

    top_movies = (
        AnalyticsEvent.objects
        .filter(event_type='view', movie__isnull=False)
        .values('movie__id', 'movie__title')
        .annotate(count=Count('id'))
        .order_by('-count')[:10]
    )

    all_movies = Movie.objects.filter(status='published')

    return render(request, 'dashboard/analytics.html', {
        'total_views': total_views,
        'total_plays': total_plays,
        'total_ad_clicks': total_ad_clicks,
        'chart_labels': json.dumps([str(d['date']) for d in daily]),
        'chart_data': json.dumps([d['count'] for d in daily]),
        'top_movies': top_movies,
        'all_movies': all_movies,
        'from_date': from_date or '',
        'to_date': to_date or '',
        'movie_id': movie_id or '',
    })


# --- PERSONS ---
@admin_required
def person_list(request):
    persons = Person.objects.all().order_by('full_name')
    return render(request, 'dashboard/persons/list.html', {'persons': persons})


@admin_required
def person_create(request):
    form = PersonForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Shaxs qo\'shildi!')
        return redirect('dashboard:person_list')
    return render(request, 'dashboard/persons/form.html', {'form': form, 'title': 'Shaxs qo\'shish'})
