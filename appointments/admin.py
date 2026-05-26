from django.contrib import admin
from .models import AvailabilitySlot, Appointment

@admin.register(AvailabilitySlot)
class AvailabilitySlotAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'date', 'start_time', 'end_time', 'is_booked')
    list_filter = ('date', 'is_booked', 'doctor')
    search_fields = ('doctor__user__username', 'doctor__user__first_name')
    date_hierarchy = 'date'

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'get_date', 'get_time', 'status')
    list_filter = ('status', 'created_at', 'doctor')
    search_fields = ('patient__username', 'patient__first_name', 'doctor__user__username')
    autocomplete_fields = ['patient', 'doctor', 'slot']
    
    @admin.display(description='Date', ordering='slot__date')
    def get_date(self, obj):
        return obj.slot.date

    @admin.display(description='Time', ordering='slot__start_time')
    def get_time(self, obj):
        return obj.slot.start_time