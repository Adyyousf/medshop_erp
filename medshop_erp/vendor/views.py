from django.shortcuts import render, get_object_or_404, redirect
from .models import Vendor
from .forms import VendorForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST

@login_required
def vendor_list(request):
    """List and search vendors"""
    query = request.GET.get('q', '')
    vendors = Vendor.objects.all()
    if query:
        vendors = vendors.filter(name__icontains=query)
    return render(request, 'vendor/vendor_list.html', {'vendors': vendors, 'query': query})

def vendor_create(request):
    """Create new vendor"""
    if request.method == 'POST':
        form = VendorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('vendor_list')
    else:
        form = VendorForm()
    return render(request, 'vendor/vendor_form.html', {'form': form, 'title': 'Add Vendor'})

def vendor_edit(request, pk):
    """Edit existing vendor"""
    vendor = get_object_or_404(Vendor, pk=pk)
    if request.method == 'POST':
        form = VendorForm(request.POST, instance=vendor)
        if form.is_valid():
            form.save()
            return redirect('vendor_list')
    else:
        form = VendorForm(instance=vendor)
    return render(request, 'vendor/vendor_form.html', {'form': form, 'title': 'Edit Vendor'})


# from .models import Vendor

@require_POST
def ajax_add_vendor(request):
    name = request.POST.get('name', '').strip()
    if not name:
        return JsonResponse({'error': 'Name is required.'}, status=400)
    vendor = Vendor.objects.create(
        name=name,
        contact_number=request.POST.get('contact_number', '').strip(),
        gstin=request.POST.get('gstin', '').strip(),
        state=request.POST.get('state', '').strip(),
        address=request.POST.get('address', '').strip()
    )
    return JsonResponse({'id': vendor.id, 'name': vendor.name})
