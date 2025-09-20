from django.urls import path
from . import views

urlpatterns = [
    path('new/', views.new_purchase, name='new_purchase'),
    path('success/<int:purchase_id>/', views.purchase_success, name='purchase_success'),
]
