from django import forms
from .models import Beneficiary


class BeneficiaryForm(forms.ModelForm):

    class Meta:
        model = Beneficiary

        fields = [
            'name',
            'age',
            'occupation',
            'income',
            'education',
            'category',
            'disability',
        ]

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),

            'age': forms.NumberInput(attrs={'class': 'form-control'}),

            'occupation': forms.TextInput(attrs={'class': 'form-control'}),

            'income': forms.NumberInput(attrs={'class': 'form-control'}),

            'education': forms.TextInput(attrs={'class': 'form-control'}),

            'category': forms.TextInput(attrs={'class': 'form-control'}),

            'disability': forms.Select(
    choices=[
        ('no', 'No'),
        ('yes', 'Yes')
    ],
    attrs={'class': 'form-select'}
),
        }