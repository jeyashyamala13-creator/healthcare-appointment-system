from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Consultation
from .forms import ConsultationForm
from appointments.models import Appointment

@login_required
def manage_consultation(request, appointment_id):
    """For Doctors: Update meeting links and private clinical notes."""
    if not request.user.is_doctor:
        return redirect('dashboard:home')
        
    appointment = get_object_or_404(Appointment, pk=appointment_id, doctor__user=request.user)
    
    # get_or_create ensures the consultation record exists
    consultation, created = Consultation.objects.get_or_create(appointment=appointment)
    
    if request.method == 'POST':
        form = ConsultationForm(request.POST, instance=consultation)
        if form.is_valid():
            form.save()
            messages.success(request, "Consultation details saved successfully.")
            return redirect('dashboard:home')
    else:
        form = ConsultationForm(instance=consultation)
        
    context = {'form': form, 'appointment': appointment}
    return render(request, 'consultations/manage.html', context)
    
@login_required
def patient_consultation_details(request, appointment_id):
    """For Patients: View meeting links and doctor summaries (hides private notes)."""
    appointment = get_object_or_404(Appointment, pk=appointment_id, patient=request.user)
    consultation = get_object_or_404(Consultation, appointment=appointment)
    
    return render(request, 'consultations/details.html', {'consultation': consultation})