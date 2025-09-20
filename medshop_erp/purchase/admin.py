from django.contrib import admin
from .models import Purchase
from .models import PurchaseItem

# Register your models here.
admin.site.register(Purchase)
admin.site.register(PurchaseItem)
