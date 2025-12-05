from django import forms
from .models import Todo, Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["avatar", "bio", "theme", "show_email"]

from django.contrib.auth.models import User

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['email']


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title"]

class UpdateEmailForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["email"]