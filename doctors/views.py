from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Doctor, Specialization

def doctor_list(request):
    """
    Displays a list of approved doctors with search and filtering capabilities.
    """
    doctors = Doctor.objects.filter(is_approved=True)
    specializations = Specialization.objects.all()

    # Get search queries from the URL (e.g., ?q=john&specialization=Cardiology)
    query = request.GET.get('q')
    spec_filter = request.GET.get('specialization')

    # Apply Text Search (Name or Hospital)
    if query:
        doctors = doctors.filter(
            Q(user__first_name__icontains=query) |
            Q(user__last_name__icontains=query) |
            Q(user__username__icontains=query) | # ITHU THAN MISS AACHU
            Q(hospital_name__icontains=query)
        )

    # Apply Specialization Filter
    if spec_filter:
        doctors = doctors.filter(specialization__name=spec_filter)

    context = {
        'doctors': doctors,
        'specializations': specializations,
        'search_query': query,
        'current_filter': spec_filter,
    }
    return render(request, 'doctors/doctor_list.html', context)

def doctor_detail(request, pk):
    """
    Displays detailed information about a specific doctor.
    """
    doctor = get_object_or_404(Doctor, pk=pk, is_approved=True)
    
    # We will fetch available slots from the appointments app in a later step
    # and pass them to this context.
    
    context = {
        'doctor': doctor,
    }
    return render(request, 'doctors/doctor_detail.html', context)

from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect
from .forms import DoctorUserUpdateForm, DoctorProfileUpdateForm

@login_required
def doctor_profile(request):
    """Allows doctors to update their professional profile."""
    if not request.user.is_doctor:
        return redirect('dashboard:home')
        
    doctor = get_object_or_404(Doctor, user=request.user)
    
    if request.method == 'POST':
        u_form = DoctorUserUpdateForm(request.POST, request.FILES, instance=request.user)
        p_form = DoctorProfileUpdateForm(request.POST, instance=doctor)
        
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Doctor profile updated successfully!')
            return redirect('doctors:doctor_profile')
    else:
        u_form = DoctorUserUpdateForm(instance=request.user)
        p_form = DoctorProfileUpdateForm(instance=doctor)

    context = {'u_form': u_form, 'p_form': p_form}
    return render(request, 'doctors/profile.html', context)