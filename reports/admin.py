from django.contrib import admin
from .models import MedicalReport

@admin.register(MedicalReport)
class MedicalReportAdmin(admin.ModelAdmin):
    list_display = ('title', 'patient', 'report_type', 'upload_date')
    list_filter = ('report_type', 'upload_date')
    search_fields = ('title', 'patient__username', 'patient__first_name')
    autocomplete_fields = ['patient']