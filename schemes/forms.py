from django import forms
from .models import Scheme

class SchemeForm(forms.ModelForm):
    class Meta:
        model = Scheme
        fields = '__all__'

        widgets = {
            'scheme_name': forms.TextInput(attrs={'class': 'form-control'}),
            'occupation': forms.TextInput(attrs={'class': 'form-control'}),
            'max_income': forms.NumberInput(attrs={'class': 'form-control'}),
            'min_age': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }