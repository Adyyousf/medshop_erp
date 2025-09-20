from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from inventory.models import Product
from sales.models import Sale
from purchase.models import Purchase
from datetime import date, timedelta
from django.db.models import F

@login_required
def home(request):
    """
    Dashboard home page showing key stats, recent sales/purchases,
    and menu links.
    """
    today = date.today()
    soon = today + timedelta(days=30)

    # Key stats
    todays_sales_count = Sale.objects.filter(date=today).count()
    low_stock_count = Product.objects.filter(quantity__lte=F('low_stock_alert')).count()
    expiring_count = Product.objects.filter(expiry_date__range=(today, soon)).count()

    # Recent 5 sales and purchases (order descending by date)
    recent_sales = Sale.objects.order_by('-date')[:5]
    recent_purchases = Purchase.objects.order_by('-date')[:5]

    context = {
        'todays_sales_count': todays_sales_count,
        'low_stock_count': low_stock_count,
        'expiring_count': expiring_count,
        'recent_sales': recent_sales,
        'recent_purchases': recent_purchases,
        'shop_name': 'My Medical Shop',  # You can make this dynamic later
        'user': request.user,
    }
    return render(request, 'core/home.html', context)
