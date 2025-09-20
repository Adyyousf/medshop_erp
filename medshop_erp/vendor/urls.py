from django.urls import path
from . import views

urlpatterns = [
    path('', views.vendor_list, name='vendor_list'),
    path('new/', views.vendor_create, name='vendor_create'),
    path('<int:pk>/edit/', views.vendor_edit, name='vendor_edit'),
    path('ajax_add/', views.ajax_add_vendor, name='ajax_add_vendor'),
]
