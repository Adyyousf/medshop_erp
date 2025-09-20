from django.urls import path
from . import views

urlpatterns = [
    path('new/', views.new_sale, name='new_sale'),
    path('success/<int:sale_id>/', views.sale_success, name='sale_success'),
    path('invoice/<int:sale_id>/', views.sale_invoice, name='sale_invoice'),

]
