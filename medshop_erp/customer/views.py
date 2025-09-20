from django.shortcuts import render, get_object_or_404, redirect
from .models import Customer
from .forms import CustomerForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST

@login_required
def customer_list(request):
    """List and search customers"""
    query = request.GET.get('q', '')
    customers = Customer.objects.all()
    if query:
        customers = customers.filter(name__icontains=query)
    return render(request, 'customer/customer_list.html', {'customers': customers, 'query': query})

def customer_create(request):
    """Create new customer"""
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customer_list')
    else:
        form = CustomerForm()
    return render(request, 'customer/customer_form.html', {'form': form, 'title': 'Add Customer'})

def customer_edit(request, pk):
    """Edit existing customer"""
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect('customer_list')
    else:
        form = CustomerForm(instance=customer)
    return render(request, 'customer/customer_form.html', {'form': form, 'title': 'Edit Customer'})

@require_POST
def ajax_add_customer(request):
    """
    Creates a Customer from AJAX POST and returns JSON with id and name.
    """
    name = request.POST.get('name', '').strip()
    if not name:
        return JsonResponse({'error': 'Name is required.'}, status=400)
    customer = Customer.objects.create(
        name=name,
        contact_number=request.POST.get('contact_number', '').strip(),
        gstin=request.POST.get('gstin', '').strip(),
        state=request.POST.get('state', '').strip(),
        address=request.POST.get('address', '').strip()
    )
    return JsonResponse({'id': customer.id, 'name': customer.name})