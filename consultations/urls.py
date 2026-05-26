from django.urls import path
from . import views

app_name = 'consultations'

urlpatterns = [
    path('manage/<int:appointment_id>/', views.manage_consultation, name='manage_consultation'),
    path('details/<int:appointment_id>/', views.patient_consultation_details, name='patient_consultation_details'),
]