from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, PatientProfile

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'phone_number')
    ordering = ('-date_joined',)
    
    # Adding custom fields to the admin form
    fieldsets = UserAdmin.fieldsets + (
        ('Healthcare System Details', {
            'fields': ('role', 'phone_number', 'profile_picture', 'address')
        }),
    )
    
    # Adding custom fields to the user creation form in admin
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Healthcare System Details', {
            'fields': ('role', 'phone_number', 'email')
        }),
    )

@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'blood_group', 'date_of_birth', 'emergency_contact_name')
    list_filter = ('blood_group',)
    search_fields = ('user__username', 'user__email', 'user__first_name', 'emergency_contact_name')
    autocomplete_fields = ['user']

admin.site.register(CustomUser, CustomUserAdmin)