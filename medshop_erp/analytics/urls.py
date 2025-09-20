from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='analytics_dashboard'),
    path('sales/', views.sales_report, name='sales_report'),
    path('products/top/', views.top_products, name='top_products'),
    path('stock/aging/', views.stock_aging, name='stock_aging'),
    path('balances/', views.balances_report, name='balances_report'),
]
