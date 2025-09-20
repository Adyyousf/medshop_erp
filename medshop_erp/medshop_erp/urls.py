"""
URL configuration for medshop_erp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [

    path('admin/', admin.site.urls),

    # Include app URLs
    path('sales/', include('sales.urls')),
    path('purchase/', include('purchase.urls')),
    path('inventory/', include('inventory.urls')),
    path('vendor/', include('vendor.urls')),
    path('customer/', include('customer.urls')),
    path('analytics/', include('analytics.urls')),
    path('', include('core.urls')),  # root goes to core app home page
    
    # Authentication URLs
    path('accounts/login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]

