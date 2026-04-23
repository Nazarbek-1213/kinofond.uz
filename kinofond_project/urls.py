from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('', include(('public_site.urls', 'public_site'), namespace='public_site')),
    path('dashboard/', include(('dashboard.urls', 'dashboard'), namespace='dashboard')),
    path('analytics/', include(('analytics.urls', 'analytics'), namespace='analytics')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
