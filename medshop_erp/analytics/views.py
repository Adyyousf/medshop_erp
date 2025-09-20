from django.shortcuts import render
from sales.models import Sale, SaleItem
from purchase.models import Purchase
from inventory.models import Product
from customer.models import Customer
from vendor.models import Vendor
from datetime import timedelta, date
# from django.db import models
from django.db.models import Sum
from datetime import timedelta, date
from django.db import models
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    today = date.today()
    soon = today + timedelta(days=30)

    sales_count = Sale.objects.count()
    purchase_count = Purchase.objects.count()
    low_stock_count = Product.objects.filter(quantity__lte=models.F('low_stock_alert')).count()
    expiring_count = Product.objects.filter(expiry_date__range=(today, soon)).count()

    # Monthly sales for last 6 months
    from django.db.models.functions import TruncMonth
    from django.utils.timezone import now
    six_months_ago = today - timedelta(days=180)

    monthly_sales = (
        Sale.objects.filter(date__gte=six_months_ago)
        .annotate(month=TruncMonth('date'))
        .values('month')
        .annotate(total=Sum('total_amount'))
        .order_by('month')
    )

    # Top 5 products by quantity sold
    top_products = (
        SaleItem.objects.values('product__name')
        .annotate(total_qty=Sum('quantity'))
        .order_by('-total_qty')[:5]
    )

    context = {
        "sales_count": sales_count,
        "purchase_count": purchase_count,
        "low_stock_count": low_stock_count,
        "expiring_count": expiring_count,
        "monthly_sales": monthly_sales,
        "top_products": top_products,
    }
    return render(request, 'analytics/dashboard.html', context)


def sales_report(request):
    """Recent sales, sorted by date."""
    sales = Sale.objects.order_by('-date')[:30]
    return render(request, 'analytics/sales_report.html', {"sales": sales})

def top_products(request):
    """Top-selling products by quantity sold."""
    from django.db.models import Sum
    # Sum sale items per product
    product_stats = SaleItem.objects.values('product__name').annotate(
        total_sold=Sum('quantity')
    ).order_by('-total_sold')[:10]
    return render(request, 'analytics/top_products.html', {"product_stats": product_stats})

def stock_aging(request):
    """Stock aging: Products grouped by expiry date."""
    products = Product.objects.filter(quantity__gt=0).order_by('expiry_date')
    return render(request, 'analytics/stock_aging.html', {"products": products})

def balances_report(request):
    """Outstanding customer/vendor balances."""
    customers = Customer.objects.filter(outstanding_due__gt=0)
    vendors = Vendor.objects.filter(outstanding_due__gt=0)
    return render(request, 'analytics/balances.html', {"customers": customers, "vendors": vendors})
