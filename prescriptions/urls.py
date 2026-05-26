from django.urls import path
from . import views

app_name = 'prescriptions'

urlpatterns = [
    path('', views.patient_prescriptions, name='patient_prescriptions'),
    path('upload/<int:appointment_id>/', views.upload_prescription, name='upload_prescription'),
]