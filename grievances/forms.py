from django import forms
from .models import Grievance

class GrievanceForm(forms.ModelForm):

    class Meta:
        model = Grievance

        fields = [
            'beneficiary',
            'subject',
            'description'
        ]

        widgets = {
            'beneficiary': forms.Select(
                attrs={'class': 'form-select'}
            ),

            'subject': forms.TextInput(
                attrs={'class': 'form-control'}
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5
                }
            ),
        }