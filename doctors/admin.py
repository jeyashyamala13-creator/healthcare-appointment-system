from django.contrib import admin
from .models import Specialization, Doctor

@admin.register(Specialization)
class SpecializationAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialization', 'registration_number', 'hospital_name', 'is_approved')
    list_filter = ('is_approved', 'specialization')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'registration_number', 'hospital_name')
    autocomplete_fields = ['user', 'specialization']
    actions = ['approve_selected_doctors', 'revoke_approval']

    @admin.action(description='Approve selected doctors')
    def approve_selected_doctors(self, request, queryset):
        updated_count = queryset.update(is_approved=True)
        self.message_user(request, f"{updated_count} doctors successfully approved.")
        
    @admin.action(description='Revoke approval for selected doctors')
    def revoke_approval(self, request, queryset):
        updated_count = queryset.update(is_approved=False)
        self.message_user(request, f"Approval revoked for {updated_count} doctors.", level='warning')