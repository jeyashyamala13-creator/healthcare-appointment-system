from django.urls import path
from . import views

app_name = 'appointments'

urlpatterns = [
    path('book/<int:doctor_id>/', views.book_appointment, name='book_appointment'),
    path('my-appointments/', views.patient_appointments, name='patient_appointments'),
    path('cancel/<int:pk>/', views.cancel_appointment, name='cancel_appointment'),
    path('dashboard/', views.doctor_appointments, name='doctor_appointments'),
]