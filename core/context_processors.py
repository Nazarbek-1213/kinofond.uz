from .models import Genre, Ad


def global_context(request):
    genres = Genre.objects.all()[:10]
    ads_sidebar = Ad.objects.filter(position='sidebar', is_active=True).first()
    return {
        'all_genres': genres,
        'sidebar_ad': ads_sidebar,
    }
