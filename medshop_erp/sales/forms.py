from django import forms
from django.forms.models import inlineformset_factory
from inventory.models import Product
from customer.models import Customer
from .models import Sale, SaleItem
from django.forms import ModelChoiceField

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['customer']

class ProductChoiceField(ModelChoiceField):
    def label_from_instance(self, obj):
        return f"{obj.name} ({obj.code})"

class SaleItemForm(forms.ModelForm):
    product = ProductChoiceField(queryset=Product.objects.all())

    class Meta:
        model = SaleItem
        fields = ['product', 'quantity', 'price']
        widgets = {
            'product': forms.Select(attrs={'class': 'product-select'}),   
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['price'].widget.attrs.update({'step': '0.01'})

# Create an inline formset for SaleItems
SaleItemFormSet = inlineformset_factory(
    Sale, 
    SaleItem, 
    form=SaleItemForm,
    extra=0,  # Number of empty forms to display
    can_delete=True,
    min_num=1,  # Minimum number of forms required
    validate_min=True
)
