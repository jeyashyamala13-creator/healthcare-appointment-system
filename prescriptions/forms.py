from django import forms
from .models import Prescription

class PrescriptionUploadForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ['prescription_file', 'medication_details']
        widgets = {
            'prescription_file': forms.FileInput(attrs={'class': 'form-control', 'accept': '.pdf'}),
            'medication_details': forms.Textarea(attrs={
                'class': 'form-control', 
                'rows': 4, 
                'placeholder': 'Alternatively, type the medication names, dosage, and duration here...'
            }),
        }