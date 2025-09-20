from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from django.db import models
from datetime import date, timedelta
from .forms import ProductForm
from django.contrib.auth.decorators import login_required

@login_required
def stock_list(request):
    """
    Show a listing of all products in stock, 
    highlight low-stock and near-expiry items, 
    and enable search/filter.
    """
    # Get query params
    query = request.GET.get('q', '')             # For name search
    show_expiring = request.GET.get('expiring')  # Show near-expiry only
    show_low = request.GET.get('low')            # Show low-stock only

    # Prepare base queryset
    products = Product.objects.all()

    # Name/code/barcode search (basic)
    if query:
        products = products.filter(
            name__icontains=query
        ) | products.filter(
            code__icontains=query
        ) | products.filter(
            brand__icontains=query
        )

    # Now or within next 30 days: expiring filter
    if show_expiring:
        soon = date.today() + timedelta(days=30)
        products = products.filter(expiry_date__lte=soon, expiry_date__gte=date.today())

    # Low-stock filter
    if show_low:
        products = products.filter(quantity__lte=models.F('low_stock_alert'))

    # For templates: highlight low and expiring
    soon = date.today() + timedelta(days=30)
    for prod in products:
        # Flag low-stock
        prod.is_low = prod.quantity <= prod.low_stock_alert
        # Flag expiring soon (not blank/null)
        prod.is_expiring = prod.expiry_date and prod.expiry_date <= soon and prod.expiry_date >= date.today()

    context = {
        "products": products,
        "query": query,
        "show_expiring": show_expiring,
        "show_low": show_low,
    }
    return render(request, "inventory/stock_list.html", context)



def product_list(request):
    """List and search products"""
    query = request.GET.get('q', '')
    products = Product.objects.all()
    if query:
        products = products.filter(name__icontains=query)
    return render(request, 'inventory/product_list.html', {'products': products, 'query': query})

def product_create(request):
    """Create new product"""
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'inventory/product_form.html', {'form': form, 'title': 'Add Product'})

def product_edit(request, pk):
    """Edit existing product"""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'inventory/product_form.html', {'form': form, 'title': 'Edit Product'})
