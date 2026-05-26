from django.contrib import admin
from .models import Prescription

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'appointment', 'created_at')
    list_filter = ('created_at', 'doctor')
    search_fields = ('patient__username', 'doctor__user__username')
    autocomplete_fields = ['patient', 'doctor', 'appointment']