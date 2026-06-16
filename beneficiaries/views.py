from django.shortcuts import render, redirect, get_object_or_404
from .models import Beneficiary
from .forms import BeneficiaryForm
from django.core.paginator import Paginator
from .models import Beneficiary

from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Beneficiary
from .ml_utils import predict_scheme

def beneficiary_list(request):

    search_query = request.GET.get('search', '')

    # Base queryset
    beneficiaries = Beneficiary.objects.all()

    # Search filter
    if search_query:
        beneficiaries = beneficiaries.filter(name__icontains=search_query)

    # Pagination
    paginator = Paginator(beneficiaries, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Dashboard data (IMPORTANT)
    total_beneficiaries = Beneficiary.objects.count()

    return render(request, 'beneficiaries/beneficiary_list.html', {
        'page_obj': page_obj,
        'search_query': search_query,
        'total_beneficiaries': total_beneficiaries
    })

def beneficiary_create(request):

    if request.method == 'POST':

        form = BeneficiaryForm(request.POST)

        if form.is_valid():

            beneficiary = form.save(commit=False)

            disability_value = (
                "yes" if beneficiary.disability else "no"
            )

            scheme = predict_scheme([
                beneficiary.age,
                float(beneficiary.income),
                beneficiary.occupation,
                beneficiary.education,
                beneficiary.category,
                disability_value,
            ])

            beneficiary.recommended_scheme = scheme

            beneficiary.save()

            return redirect('beneficiary_list')

    else:
        form = BeneficiaryForm()

    return render(
        request,
        'beneficiaries/beneficiary_form.html',
        {'form': form}
    )


def beneficiary_update(request, pk):
    beneficiary = get_object_or_404(Beneficiary, pk=pk)

    if request.method == 'POST':
        form = BeneficiaryForm(request.POST, instance=beneficiary)

        if form.is_valid():
            form.save()
            return redirect('beneficiary_list')

    else:
        form = BeneficiaryForm(instance=beneficiary)

    return render(request, 'beneficiaries/beneficiary_form.html', {
        'form': form
    })


def beneficiary_delete(request, pk):
    beneficiary = get_object_or_404(Beneficiary, pk=pk)

    if request.method == 'POST':
        beneficiary.delete()
        return redirect('beneficiary_list')

    return render(request, 'beneficiaries/beneficiary_confirm_delete.html', {
        'beneficiary': beneficiary
    })