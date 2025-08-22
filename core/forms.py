from django import forms
from usuario.models import Usuario

class LoginForm(forms.Form):
    usuario = forms.CharField(max_length=45)
    password = forms.CharField(widget=forms.PasswordInput)