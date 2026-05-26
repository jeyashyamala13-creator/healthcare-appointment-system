from django.shortcuts import render
from doctors.models import Doctor, Specialization

def home(request):
    """
    Main landing page displaying featured doctors and specializations.
    """
    # Fetch only approved doctors to show on the homepage
    featured_doctors = Doctor.objects.filter(is_approved=True).order_by('-experience_years')[:4]
    specializations = Specialization.objects.all()[:8]
    
    context = {
        'featured_doctors': featured_doctors,
        'specializations': specializations
    }
    return render(request, 'dashboard/home.html', context)