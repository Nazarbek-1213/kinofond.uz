from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models import Avg


class User(AbstractUser):
    ROLE_CHOICES = [('user', 'User'), ('admin', 'Admin')]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True)

    def is_admin_user(self):
        return self.role == 'admin' or self.is_staff or self.is_superuser

    def __str__(self):
        return self.username


class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class Person(models.Model):
    full_name = models.CharField(max_length=200)
    photo = models.ImageField(upload_to='persons/', null=True, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.full_name


class Movie(models.Model):
    STATUS_CHOICES = [('draft', 'Draft'), ('published', 'Published'), ('archived', 'Archived')]

    title = models.CharField(max_length=300)
    description = models.TextField()
    release_year = models.PositiveIntegerField()
    duration = models.PositiveIntegerField(help_text='Duration in minutes')
    poster = models.ImageField(upload_to='posters/', null=True, blank=True)
    video = models.FileField(upload_to='videos/', null=True, blank=True)
    video_url = models.URLField(blank=True, help_text='External video URL (YouTube embed, etc.)')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    rating = models.FloatField(default=0.0)
    views_count = models.PositiveIntegerField(default=0)
    genres = models.ManyToManyField(Genre, through='MovieGenre', blank=True)
    persons = models.ManyToManyField(Person, through='MoviePerson', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def update_rating(self):
        avg = self.ratings.aggregate(avg=Avg('rating'))['avg']
        self.rating = avg or 0.0
        self.save(update_fields=['rating'])

    def __str__(self):
        return self.title


class MovieGenre(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('movie', 'genre')


class MoviePerson(models.Model):
    ROLE_CHOICES = [('actor', 'Actor'), ('director', 'Director'), ('producer', 'Producer')]
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='movie_persons')
    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    character_name = models.CharField(max_length=200, blank=True)

    class Meta:
        unique_together = ('movie', 'person', 'role')


class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ratings')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='ratings')
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'movie')

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.movie.update_rating()


class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'movie')


class News(models.Model):
    title = models.CharField(max_length=300)
    content = models.TextField()
    document = models.FileField(upload_to='news_docs/', null=True, blank=True)
    thumbnail = models.ImageField(upload_to='news_thumbs/', null=True, blank=True)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'News'

    def __str__(self):
        return self.title


class Ad(models.Model):
    POSITION_CHOICES = [
        ('home_top', 'Home Top'),
        ('sidebar', 'Sidebar'),
        ('player', 'Player'),
        ('home_bottom', 'Home Bottom'),
    ]
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='ads/')
    redirect_url = models.URLField()
    position = models.CharField(max_length=20, choices=POSITION_CHOICES)
    is_active = models.BooleanField(default=True)
    clicks = models.PositiveIntegerField(default=0)
    impressions = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.position})"


class Upload(models.Model):
    FILE_TYPE_CHOICES = [('image', 'Image'), ('video', 'Video'), ('document', 'Document'), ('other', 'Other')]
    file = models.FileField(upload_to='uploads/')
    file_type = models.CharField(max_length=20, choices=FILE_TYPE_CHOICES)
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.file)
