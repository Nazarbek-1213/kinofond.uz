from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from .models import AnalyticsEvent
from core.models import Movie, Ad
import json


def track_event(request, event_type, movie_id=None, ad_id=None):
    movie = None
    ad = None
    if movie_id:
        try:
            movie = Movie.objects.get(pk=movie_id)
        except Movie.DoesNotExist:
            pass
    if ad_id:
        try:
            ad = Ad.objects.get(pk=ad_id)
            ad.clicks += 1
            ad.save(update_fields=['clicks'])
        except Ad.DoesNotExist:
            pass

    AnalyticsEvent.objects.create(
        user=request.user if request.user.is_authenticated else None,
        movie=movie,
        ad=ad,
        event_type=event_type,
        ip_address=request.META.get('REMOTE_ADDR'),
        user_agent=request.META.get('HTTP_USER_AGENT', '')[:500],
    )


@require_POST
def track_play(request, movie_id):
    track_event(request, 'play', movie_id=movie_id)
    try:
        movie = Movie.objects.get(pk=movie_id)
        movie.views_count += 1
        movie.save(update_fields=['views_count'])
    except Movie.DoesNotExist:
        pass
    return JsonResponse({'status': 'ok'})


@require_POST
def track_ad_click(request, ad_id):
    track_event(request, 'ad_click', ad_id=ad_id)
    return JsonResponse({'status': 'ok'})
