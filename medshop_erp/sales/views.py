from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.conf import settings
from decimal import Decimal, ROUND_HALF_UP
from .forms import SaleForm, SaleItemFormSet
from .models import Sale, SaleItem
from inventory.models import Product

SHOP_STATE = 'KA'  # Your shop's state code
shop_info = settings.SHOP_INFO

@login_required
def new_sale(request):
    if request.method == 'POST':
        sale_form = SaleForm(request.POST)
        formset = SaleItemFormSet(request.POST)
        
        if sale_form.is_valid() and formset.is_valid():
            # Create the sale instance
            sale = sale_form.save(commit=False)
            sale.bill_number = f"{timezone.now().strftime('%Y%m%d%H%M%S')}"
            sale.total_amount = Decimal('0.00')  # Will calculate below
            sale.save()
            
            total_amount = Decimal('0.00')
            
            # Process each item in the formset
            for form in formset:
                if form.cleaned_data and not form.cleaned_data.get('DELETE', False):
                    sale_item = form.save(commit=False)
                    sale_item.sale = sale
                    
                    product = sale_item.product
                    quantity = sale_item.quantity
                    
                    # Check stock availability
                    if product.quantity < quantity:
                        # If insufficient stock, delete the sale and show error
                        sale.delete()
                        return render(request, 'sales/new_sale.html', {
                            'sale_form': sale_form,
                            'formset': formset,
                            'error': f"Insufficient stock for {product.name}. Available: {product.quantity}"
                        })
                    
                    # Set unit price from product
                    sale_item.price = form.cleaned_data['price']
                    
                    # Calculate GST based on customer state
                    customer_state = getattr(sale.customer, 'state', None) or SHOP_STATE
                    taxable_value = sale_item.price * sale_item.quantity
                    gst_rate = product.gst_rate or Decimal('12.00')
                    
                    sale_item.gst_rate = gst_rate
                    
                    # Determine intra-state or inter-state supply
                    if customer_state == SHOP_STATE:
                        # Intra-state: CGST + SGST
                        cgst_amount = (taxable_value * (gst_rate / 2) / 100).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
                        sgst_amount = cgst_amount
                        igst_amount = Decimal('0.00')
                    else:
                        # Inter-state: IGST only
                        cgst_amount = Decimal('0.00')
                        sgst_amount = Decimal('0.00')
                        igst_amount = (taxable_value * gst_rate / 100).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
                    
                    sale_item.cgst_amount = cgst_amount
                    sale_item.sgst_amount = sgst_amount
                    sale_item.igst_amount = igst_amount
                    
                    # Calculate line total (taxable + taxes)
                    line_total = taxable_value + cgst_amount + sgst_amount + igst_amount
                    total_amount += line_total
                    
                    # Save the sale item
                    sale_item.save()
                    
                    # Reduce stock
                    product.quantity -= sale_item.quantity
                    product.save()
            
            # Update sale total
            sale.total_amount = total_amount
            sale.save()
            
            return redirect('sale_success', sale_id=sale.id)
    else:
        sale_form = SaleForm()
        formset = SaleItemFormSet()
    
    products = Product.objects.all()

    return render(request, 'sales/new_sale.html', {
        'sale_form': sale_form,
        'formset': formset,
        'products': Product.objects.all(),
    })

@login_required
def sale_success(request, sale_id):
    sale = get_object_or_404(Sale, id=sale_id)
    return render(request, 'sales/sale_success.html', {'sale': sale})

@login_required
def sale_invoice(request, sale_id):
    sale = get_object_or_404(Sale, id=sale_id)
    items = sale.items.all()

    # Calculate totals from individual items
    subtotal = sum(item.quantity * item.price for item in items)
    total_cgst = sum(item.cgst_amount for item in items)
    total_sgst = sum(item.sgst_amount for item in items)
    total_igst = sum(item.igst_amount for item in items)
    total = subtotal + total_cgst + total_sgst + total_igst

    context = {
        'sale': sale,
        'items': items,
        'shop_info': shop_info,
        'subtotal': subtotal,
        'cgst': total_cgst,
        'sgst': total_sgst, 
        'igst': total_igst,
        'total': total,
    }
    return render(request, 'sales/sale_invoice.html', context)
