from django.db import models
from django.conf import settings


class AnalyticsEvent(models.Model):
    EVENT_CHOICES = [
        ('view', 'Movie View'),
        ('play', 'Movie Play'),
        ('click', 'Click'),
        ('ad_click', 'Ad Click'),
        ('search', 'Search'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    movie = models.ForeignKey('core.Movie', on_delete=models.SET_NULL, null=True, blank=True, related_name='analytics')
    ad = models.ForeignKey('core.Ad', on_delete=models.SET_NULL, null=True, blank=True)
    event_type = models.CharField(max_length=20, choices=EVENT_CHOICES)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.event_type} - {self.created_at}"
