from django import forms
from django.forms.models import inlineformset_factory
from .models import Purchase, PurchaseItem
from inventory.models import Product
from vendor.models import Vendor

class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ['invoice_number', 'vendor']

class PurchaseItemForm(forms.ModelForm):
    class Meta:
        model = PurchaseItem
        fields = ['product', 'quantity', 'price']

# Inline formset for PurchaseItem
PurchaseItemFormSet = inlineformset_factory(
    Purchase,
    PurchaseItem,
    form=PurchaseItemForm,
    extra=0,
    can_delete=True,
    min_num=1,
    validate_min=True
)
