from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import MedicalReport
from .forms import MedicalReportForm

@login_required
def patient_reports(request):
    """Displays and processes uploads for patient medical reports."""
    if not request.user.is_patient:
        messages.error(request, "Access denied. Patient area only.")
        return redirect('dashboard:home')
        
    reports = MedicalReport.objects.filter(patient=request.user)
    
    if request.method == 'POST':
        form = MedicalReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.patient = request.user
            report.save()
            messages.success(request, "Medical report uploaded securely.")
            return redirect('reports:patient_reports')
    else:
        form = MedicalReportForm()
        
    context = {
        'reports': reports,
        'form': form
    }
    return render(request, 'reports/report_list.html', context)

@login_required
def delete_report(request, pk):
    """Securely deletes a medical report."""
    report = get_object_or_404(MedicalReport, pk=pk, patient=request.user)
    if request.method == 'POST':
        report.delete()
        messages.success(request, "Report permanently deleted.")
        return redirect('reports:patient_reports')
    return render(request, 'reports/delete_confirm.html', {'report': report})