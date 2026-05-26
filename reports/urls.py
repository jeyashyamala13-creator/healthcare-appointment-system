from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.patient_reports, name='patient_reports'),
    path('delete/<int:pk>/', views.delete_report, name='delete_report'),
]