from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User, Rating, Movie, Genre, Person, News, Ad


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-input'


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-input'


class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['rating']
        widgets = {'rating': forms.HiddenInput()}


class MovieForm(forms.ModelForm):
    genre_ids = forms.ModelMultipleChoiceField(
        queryset=Genre.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Movie
        fields = ['title', 'description', 'release_year', 'duration', 'poster', 'video', 'video_url', 'status']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 4}),
            'release_year': forms.NumberInput(attrs={'class': 'form-input'}),
            'duration': forms.NumberInput(attrs={'class': 'form-input'}),
            'video_url': forms.URLInput(attrs={'class': 'form-input'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title', 'content', 'document', 'thumbnail', 'is_published']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'content': forms.Textarea(attrs={'class': 'form-input', 'rows': 6}),
        }


class AdForm(forms.ModelForm):
    class Meta:
        model = Ad
        fields = ['title', 'image', 'redirect_url', 'position', 'is_active']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'redirect_url': forms.URLInput(attrs={'class': 'form-input'}),
            'position': forms.Select(attrs={'class': 'form-select'}),
        }


class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = ['full_name', 'photo', 'bio']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input'}),
            'bio': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }
