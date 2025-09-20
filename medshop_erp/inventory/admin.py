from django.contrib import admin
from .models import Product

admin.site.register(Product)

# @admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'brand', 'quantity', 'unit_price', 'hsn_code', 'gst_rate')
    # search_fields = ['name', 'code', 'brand', 'generic_name']
    # list_filter = ['expiry_date', 'brand']