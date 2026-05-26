from django.db import models
from accounts.models import CustomUser

class MedicalReport(models.Model):
    """
    Lab results, scans, and other medical documents uploaded by the patient.
    """
    REPORT_TYPES = (
        ('blood_test', 'Blood Test'),
        ('xray', 'X-Ray'),
        ('mri', 'MRI Scan'),
        ('ct_scan', 'CT Scan'),
        ('other', 'Other'),
    )

    patient = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='medical_reports')
    
    title = models.CharField(max_length=200, help_text="E.g., Complete Blood Count - Jan 2024")
    report_type = models.CharField(max_length=20, choices=REPORT_TYPES, default='other')
    
    # File upload setup
    report_file = models.FileField(upload_to='reports/%Y/%m/')
    
    description = models.TextField(blank=True, null=True)
    
    upload_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Medical Report'
        verbose_name_plural = 'Medical Reports'
        ordering = ['-upload_date']

    def __str__(self):
        return f"{self.title} - {self.patient.username}"