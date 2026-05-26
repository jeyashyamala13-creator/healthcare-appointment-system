from django.db import models
from accounts.models import CustomUser
from django.core.validators import MinValueValidator

class Specialization(models.Model):
    """
    Categories of medical specialties (e.g., Cardiology, Neurology).
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    icon = models.ImageField(upload_to='specialization_icons/', null=True, blank=True, help_text="Upload a square icon for the UI.")
    
    class Meta:
        verbose_name = 'Specialization'
        verbose_name_plural = 'Specializations'
        ordering = ['name']

    def __str__(self):
        return self.name


class Doctor(models.Model):
    """
    Professional profile for doctors.
    """
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='doctor_profile')
    specialization = models.ForeignKey(Specialization, on_delete=models.SET_NULL, null=True, related_name='doctors')
    
    registration_number = models.CharField(max_length=100, unique=True, help_text="Medical Council Registration Number")
    hospital_name = models.CharField(max_length=200, help_text="Current practicing hospital or clinic")
    
    experience_years = models.PositiveIntegerField(validators=[MinValueValidator(0)], default=0)
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    
    bio = models.TextField(blank=True, null=True, help_text="Brief introduction about the doctor's expertise and background.")
    
    is_approved = models.BooleanField(default=False, help_text="Admin must approve doctors before they appear in public searches.")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'
        ordering = ['-created_at']

    def __str__(self):
        return f"Dr. {self.user.get_full_name() or self.user.username} - {self.specialization}"