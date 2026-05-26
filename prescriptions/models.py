from django.db import models
from accounts.models import CustomUser
from doctors.models import Doctor
from appointments.models import Appointment

class Prescription(models.Model):
    """
    Digital prescription uploaded by the doctor for a specific appointment.
    """
    patient = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='prescriptions')
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, related_name='issued_prescriptions')
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE, related_name='prescription')
    
    # Ensure PDF upload functionality
    prescription_file = models.FileField(upload_to='prescriptions/%Y/%m/', help_text="Upload prescription as PDF")
    
    # Optional text-based medication list if the doctor prefers typing over uploading a PDF
    medication_details = models.TextField(blank=True, null=True, help_text="Text format of prescribed medicines, dosage, and duration.")
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Prescription'
        verbose_name_plural = 'Prescriptions'
        ordering = ['-created_at']

    def __str__(self):
        return f"Prescription - {self.patient.username} by Dr. {self.doctor.user.username if self.doctor else 'Unknown'}"