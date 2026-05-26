from django import forms
from .models import Consultation

class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['meeting_link', 'doctor_notes', 'summary']
        widgets = {
            'meeting_link': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://meet.google.com/...'}),
            'doctor_notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Private notes (Patient cannot see this)'}),
            'summary': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Summary of visit (Patient CAN see this)'}),
        }