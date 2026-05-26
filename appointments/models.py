from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError
from accounts.models import CustomUser
from doctors.models import Doctor

class AvailabilitySlot(models.Model):
    """
    Time slots created by doctors to indicate when they are available for booking.
    """
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='available_slots')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_booked = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Availability Slot'
        verbose_name_plural = 'Availability Slots'
        unique_together = ('doctor', 'date', 'start_time')
        ordering = ['date', 'start_time']

    def clean(self):
        if self.start_time >= self.end_time:
            raise ValidationError("End time must be after start time.")
        
        # Prevent creating slots in the past
        if self.date < timezone.now().date():
            raise ValidationError("Cannot create availability slots in the past.")

    def __str__(self):
        return f"{self.doctor.user.get_full_name()} | {self.date} | {self.start_time.strftime('%I:%M %p')} - {self.end_time.strftime('%I:%M %p')}"


class Appointment(models.Model):
    """
    Actual booked appointments linking a patient, a doctor, and a specific time slot.
    """
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    
    patient = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='appointments_as_patient')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments_as_doctor')
    
    # OneToOne ensures a slot can only be booked by one appointment
    slot = models.OneToOneField(AvailabilitySlot, on_delete=models.PROTECT, related_name='appointment')
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    patient_notes = models.TextField(blank=True, null=True, help_text="Symptoms or reasons for visit provided by patient")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Appointment'
        verbose_name_plural = 'Appointments'
        ordering = ['-created_at']

    def clean(self):
        # FIX: Check if patient attribute exists before validating
        if hasattr(self, 'patient') and self.patient_id is not None:
            if not self.patient.is_patient:
                raise ValidationError("The user booking the appointment must be a patient.")

    def __str__(self):
        return f"Appt: {self.patient.username} with Dr. {self.doctor.user.username} on {self.slot.date}"