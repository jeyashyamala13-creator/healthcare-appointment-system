from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Appointment, AvailabilitySlot
from doctors.models import Doctor
from .forms import AppointmentBookingForm

@login_required
def book_appointment(request, doctor_id):
    """Handles the appointment booking logic and slot validation."""
    if not request.user.is_patient:
        messages.error(request, "Only patients can book appointments.")
        return redirect('dashboard:home')
        
    doctor = get_object_or_404(Doctor, id=doctor_id, is_approved=True)
    
    # Fetch only future slots that haven't been booked yet
    available_slots = AvailabilitySlot.objects.filter(
        doctor=doctor, 
        is_booked=False, 
        date__gte=timezone.now().date()
    ).order_by('date', 'start_time')
    
    if request.method == 'POST':
        slot_id = request.POST.get('slot_id')
        form = AppointmentBookingForm(request.POST)
        
        if not slot_id:
            messages.error(request, "Please select an available time slot.")
        elif form.is_valid():
            # Securely fetch the exact slot to prevent tampering
            slot = get_object_or_404(AvailabilitySlot, id=slot_id, doctor=doctor, is_booked=False)
            
            # Create the appointment
            appointment = form.save(commit=False)
            appointment.patient = request.user
            appointment.doctor = doctor
            appointment.slot = slot
            appointment.save()
            
            # Immediately mark slot as booked to prevent double-booking
            slot.is_booked = True
            slot.save()
            
            messages.success(request, f"Appointment booked successfully with Dr. {doctor.user.last_name}!")
            return redirect('appointments:patient_appointments')
    else:
        form = AppointmentBookingForm()
        
    context = {
        'doctor': doctor,
        'slots': available_slots,
        'form': form
    }
    return render(request, 'appointments/book_appointment.html', context)

@login_required
def patient_appointments(request):
    """Displays all past and upcoming appointments for a patient."""
    if not request.user.is_patient:
        return redirect('dashboard:home')
        
    appointments = Appointment.objects.filter(patient=request.user)
    return render(request, 'appointments/patient_list.html', {'appointments': appointments})

@login_required
def cancel_appointment(request, pk):
    """Allows patients to cancel pending appointments and frees up the slot."""
    appointment = get_object_or_404(Appointment, pk=pk, patient=request.user, status='pending')
    
    if request.method == 'POST':
        appointment.status = 'cancelled'
        appointment.save()
        
        # Free up the slot for other patients
        appointment.slot.is_booked = False
        appointment.slot.save()
        
        messages.success(request, "Your appointment has been cancelled.")
        return redirect('appointments:patient_appointments')
        
    return render(request, 'appointments/cancel_confirm.html', {'appointment': appointment})

@login_required
def doctor_appointments(request):
    """Dashboard for Doctors to view their patient appointments."""
    if not request.user.is_doctor:
        return redirect('dashboard:home')
        
    appointments = Appointment.objects.filter(doctor__user=request.user).order_by('-slot__date', '-slot__start_time')
    return render(request, 'appointments/doctor_list.html', {'appointments': appointments})