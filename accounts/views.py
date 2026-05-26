from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PatientSignUpForm, UserUpdateForm, PatientProfileUpdateForm

def register(request):
    """Handles patient registration."""
    if request.user.is_authenticated:
        return redirect('dashboard:home')
        
    if request.method == 'POST':
        form = PatientSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to the Healthcare Booking System.')
            return redirect('dashboard:home')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PatientSignUpForm()
        
    return render(request, 'accounts/register.html', {'form': form})

def user_login(request):
    """Handles user login and role-based redirection."""
    if request.user.is_authenticated:
        return redirect('dashboard:home')
        
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            
            # Role-based redirects can be expanded here later
            if user.is_doctor:
                return redirect('dashboard:home') # Update to doctor dashboard later
            return redirect('dashboard:home')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
        
    return render(request, 'accounts/login.html', {'form': form})

def user_logout(request):
    """Logs out the user securely."""
    logout(request)
    messages.info(request, 'You have been logged out securely.')
    return redirect('dashboard:home')

@login_required
def patient_profile(request):
    """Allows patients to view and update their profile and medical history."""
    if not request.user.is_patient:
        messages.error(request, 'Access denied. Patient profile only.')
        return redirect('dashboard:home')
        
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, request.FILES, instance=request.user)
        p_form = PatientProfileUpdateForm(request.POST, instance=request.user.patient_profile)
        
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('accounts:profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = PatientProfileUpdateForm(instance=request.user.patient_profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'accounts/profile.html', context)