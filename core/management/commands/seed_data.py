from django.core.management.base import BaseCommand
from django.utils.text import slugify
from core.models import User, Genre, Movie, News, Ad


class Command(BaseCommand):
    help = 'Seed initial demo data'

    def handle(self, *args, **options):
        # Create admin
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@kinofond.uz', 'admin123', role='admin')
            self.stdout.write(self.style.SUCCESS('Admin created: admin / admin123'))

        # Create demo user
        if not User.objects.filter(username='demo').exists():
            User.objects.create_user('demo', 'demo@kinofond.uz', 'demo1234')
            self.stdout.write(self.style.SUCCESS('Demo user created: demo / demo1234'))

        # Genres
        genre_names = ['Drama', 'Komediya', 'Triller', 'Romantik', 'Jangari', 'Animatsiya', 'Tarixiy', 'Hujjatli']
        genres = []
        for name in genre_names:
            g, _ = Genre.objects.get_or_create(name=name, defaults={'slug': slugify(name)})
            genres.append(g)
        self.stdout.write(self.style.SUCCESS(f'{len(genres)} genres created'))

        # Movies
        movies_data = [
            {'title': "Alpomish", 'desc': "Qadimiy o'zbek eposi asosida yaratilgan badiiy film.", 'year': 2022},
            {'title': "Navbahor", 'desc': "Zamonaviy O'zbekistondagi sevgi va sadoqat haqida.", 'year': 2023},
            {'title': "Toshkent Oqshomlari", 'desc': "Toshkent shahrida kechgan voqealar.", 'year': 2021},
            {'title': "Samarqand Sirları", 'desc': "Qadimiy shahar sirlari va arxeologik kashfiyotlar.", 'year': 2020},
            {'title': "Yangi Yil Kechasi", 'desc': "Yangi yil arafasidagi shirin voqealar.", 'year': 2023},
            {'title': "Tog' Bolasi", 'desc': "Tog' qishlog'ida ulg'aygan yigitning hayot yo'li.", 'year': 2019},
        ]
        for i, md in enumerate(movies_data):
            if not Movie.objects.filter(title=md['title']).exists():
                m = Movie.objects.create(
                    title=md['title'], description=md['desc'],
                    release_year=md['year'], duration=90 + i * 5,
                    status='published', views_count=i * 150 + 50,
                    video_url='https://www.youtube.com/embed/dQw4w9WgXcQ'
                )
                if genres:
                    from core.models import MovieGenre
                    MovieGenre.objects.get_or_create(movie=m, genre=genres[i % len(genres)])
        self.stdout.write(self.style.SUCCESS('Movies created'))

        # News
        news_data = [
            "O'zbek kinematografiyasiga yangi moliyaviy yordam ajratildi",
            "KinoFond 2025 yilgi eng yaxshi filmlar tanlovini e'lon qildi",
            "Xalqaro kino festivali Toshkentda o'tkaziladi",
        ]
        for title in news_data:
            if not News.objects.filter(title=title).exists():
                News.objects.create(
                    title=title,
                    content=f"{title}. Batafsil ma'lumot uchun rasmiy saytga murojaat qiling. "
                            "O'zbek kinematografiyasi jadal rivojlanmoqda. Har yili yangi filmlar suratga olinmoqda.",
                    is_published=True
                )
        self.stdout.write(self.style.SUCCESS('News created'))

        self.stdout.write(self.style.SUCCESS('✓ Seed data loaded successfully!'))
