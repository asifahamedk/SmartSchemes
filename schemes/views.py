from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Scheme
from .forms import SchemeForm


# LIST + SEARCH + PAGINATION
def scheme_list(request):

    search_query = request.GET.get('search', '')

    schemes = Scheme.objects.all()

    if search_query:
        schemes = schemes.filter(scheme_name__icontains=search_query)

    paginator = Paginator(schemes, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'schemes/scheme_list.html', {
        'page_obj': page_obj,
        'search_query': search_query,
        'total_schemes': Scheme.objects.count()
    })


# CREATE
def scheme_create(request):

    if request.method == 'POST':
        form = SchemeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('scheme_list')
    else:
        form = SchemeForm()

    return render(request, 'schemes/scheme_form.html', {
        'form': form
    })


# UPDATE
def scheme_update(request, pk):

    scheme = get_object_or_404(Scheme, pk=pk)

    if request.method == 'POST':
        form = SchemeForm(request.POST, instance=scheme)
        if form.is_valid():
            form.save()
            return redirect('scheme_list')
    else:
        form = SchemeForm(instance=scheme)

    return render(request, 'schemes/scheme_form.html', {
        'form': form
    })


# DELETE
def scheme_delete(request, pk):

    scheme = get_object_or_404(Scheme, pk=pk)

    if request.method == 'POST':
        scheme.delete()
        return redirect('scheme_list')

    return render(request, 'schemes/scheme_confirm_delete.html', {
        'scheme': scheme
    })