from django import forms
from .models import Name

class NameForm(forms.ModelForm):
    class Meta:
        model = Name
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите ваше имя',
                'style': 'width: 300px; padding: 10px; font-size: 16px;'
            })
        }
        labels = {
            'name': ''
        }