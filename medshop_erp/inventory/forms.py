from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'code', 'brand', 'batch_number', 'expiry_date', 'quantity', 'unit_price', 'generic_name', 'low_stock_alert', 'hsn_code', 'gst_rate']
