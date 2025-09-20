from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from decimal import Decimal, ROUND_HALF_UP
from .forms import PurchaseForm, PurchaseItemFormSet
from .models import Purchase, PurchaseItem
from inventory.models import Product

@login_required
def new_purchase(request):
    if request.method == 'POST':
        purchase_form = PurchaseForm(request.POST)
        formset = PurchaseItemFormSet(request.POST)
        if purchase_form.is_valid() and formset.is_valid():
            purchase = purchase_form.save(commit=False)
            purchase.date = timezone.now().date()
            purchase.total_amount = Decimal('0.00')
            purchase.save()
            total_amount = Decimal('0.00')
            for form in formset:
                if form.cleaned_data and not form.cleaned_data.get('DELETE', False):
                    purchase_item = form.save(commit=False)
                    purchase_item.purchase = purchase
                    product = purchase_item.product
                    qty = purchase_item.quantity
                    # Use entered price
                    purchase_item.price = form.cleaned_data['price']

                    # You can further calculate GST if desired, for reporting
                    # If you wish: handle HSN, GST rate per item from product

                    purchase_item.save()

                    # Update stock
                    product.quantity += qty
                    product.save()
                    # Sum to bill total
                    total_amount += purchase_item.price * qty
            purchase.total_amount = total_amount
            purchase.save()
            return redirect('purchase_success', purchase_id=purchase.id)
    else:
        purchase_form = PurchaseForm()
        formset = PurchaseItemFormSet()
    products = Product.objects.all()
    return render(request, 'purchase/new_purchase.html', {
        'purchase_form': purchase_form,
        'formset': formset,
        'products': products,
    })

@login_required
def purchase_success(request, purchase_id):
    purchase = get_object_or_404(Purchase, id=purchase_id)
    return render(request, 'purchase/purchase_success.html', {'purchase': purchase})
