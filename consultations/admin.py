from django.contrib import admin
from .models import Consultation

@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('appointment', 'created_at')
    search_fields = ('appointment__patient__username', 'appointment__doctor__user__username')
    autocomplete_fields = ['appointment']
    date_hierarchy = 'created_at'