from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Prescription
from .forms import PrescriptionUploadForm
from appointments.models import Appointment

@login_required
def patient_prescriptions(request):
    """Allows patients to view and download their prescriptions."""
    if not request.user.is_patient:
        return redirect('dashboard:home')
    prescriptions = Prescription.objects.filter(patient=request.user)
    return render(request, 'prescriptions/patient_list.html', {'prescriptions': prescriptions})

@login_required
def upload_prescription(request, appointment_id):
    """Allows doctors to upload a PDF prescription for a specific appointment."""
    if not request.user.is_doctor:
        messages.error(request, "Access denied. Doctor access required.")
        return redirect('dashboard:home')
        
    # Ensure the doctor can only upload for THEIR appointments
    appointment = get_object_or_404(Appointment, pk=appointment_id, doctor__user=request.user)
    
    if hasattr(appointment, 'prescription'):
        messages.info(request, "A prescription has already been uploaded for this appointment.")
        return redirect('dashboard:home') # Update to doctor dashboard later
        
    if request.method == 'POST':
        form = PrescriptionUploadForm(request.POST, request.FILES)
        if form.is_valid():
            prescription = form.save(commit=False)
            prescription.patient = appointment.patient
            prescription.doctor = appointment.doctor
            prescription.appointment = appointment
            prescription.save()
            
            # Mark appointment as completed since prescription is given
            appointment.status = 'completed'
            appointment.save()
            
            messages.success(request, "Prescription uploaded and appointment marked as completed.")
            return redirect('dashboard:home')
    else:
        form = PrescriptionUploadForm()
        
    context = {'form': form, 'appointment': appointment}
    return render(request, 'prescriptions/upload.html', context)