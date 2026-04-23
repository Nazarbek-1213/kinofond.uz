from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Movie, Genre, Person, MoviePerson, MovieGenre, Rating, Favorite, News, Ad, Upload

admin.site.register(User, UserAdmin)
admin.site.register(Movie)
admin.site.register(Genre)
admin.site.register(Person)
admin.site.register(News)
admin.site.register(Ad)
admin.site.register(Rating)
admin.site.register(Favorite)
