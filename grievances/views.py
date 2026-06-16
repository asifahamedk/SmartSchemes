from django.shortcuts import render, redirect, get_object_or_404

from .models import Grievance
from .forms import GrievanceForm

from beneficiaries.models import Beneficiary

def grievance_list(request):

    grievances = Grievance.objects.all().order_by('-created_at')

    total_beneficiaries = Beneficiary.objects.count()

    return render(
        request,
        'grievances/grievance_list.html',
        {
            'grievances': grievances,
            'total_beneficiaries': total_beneficiaries,
        }
    )


def grievance_create(request):

    if request.method == 'POST':

        form = GrievanceForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('grievance_list')

    else:
        form = GrievanceForm()

    return render(
        request,
        'grievances/grievance_form.html',
        {'form': form}
    )
def grievance_edit(request, pk):

    grievance = get_object_or_404(
        Grievance,
        pk=pk
    )

    if request.method == 'POST':

        form = GrievanceForm(
            request.POST,
            instance=grievance
        )

        if form.is_valid():

            form.save()

            return redirect('grievance_list')

    else:

        form = GrievanceForm(
            instance=grievance
        )

    return render(
        request,
        'grievances/grievance_form.html',
        {'form': form}
    )
def grievance_delete(request, pk):

    grievance = get_object_or_404(
        Grievance,
        pk=pk
    )

    grievance.delete()

    return redirect('grievance_list')

def update_status(request, pk):
    grievance = get_object_or_404(Grievance, pk=pk)

    if grievance.status == 'Pending':
        grievance.status = 'In Progress'

    elif grievance.status == 'In Progress':
        grievance.status = 'Resolved'

    grievance.save()

    return redirect('grievance_list')