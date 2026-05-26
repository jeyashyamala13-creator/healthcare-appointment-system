from django.db import models
from appointments.models import Appointment

class Consultation(models.Model):
    """
    Online consultation details linked to a specific confirmed appointment.
    """
    appointment = models.OneToOneField(
        Appointment, 
        on_delete=models.CASCADE, 
        related_name='consultation_details'
    )
    
    # Can store Google Meet, Zoom, or custom WebRTC links
    meeting_link = models.URLField(max_length=500, blank=True, null=True)
    
    # Doctor's private notes not visible to the patient
    doctor_notes = models.TextField(blank=True, null=True)
    
    # Summary visible to the patient
    summary = models.TextField(blank=True, null=True, help_text="Brief summary of the consultation for the patient.")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Consultation'
        verbose_name_plural = 'Consultations'

    def __str__(self):
        return f"Consultation for Appt ID: {self.appointment.id}"