from django import forms

from .models import TestDrive
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class CustomAuthenticationForm(AuthenticationForm):
    class Meta:
        fields = ('username', 'password')

class TestDriveForm(forms.ModelForm):
    class Meta:
        model = TestDrive
        fields = ['date']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }



class CarSearchForm(forms.Form):
    make = forms.CharField(required=False, max_length=100)
    model = forms.CharField(required=False, max_length=100)
    