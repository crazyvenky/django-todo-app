from django import forms
from .models import Todo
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