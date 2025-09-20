from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=30, unique=True)
    brand = models.CharField(max_length=50, blank=True)
    batch_number = models.CharField(max_length=30, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    quantity = models.PositiveIntegerField(default=0)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    generic_name = models.CharField(max_length=100, blank=True)
    low_stock_alert = models.PositiveIntegerField(default=10)
    hsn_code = models.CharField(max_length=15, blank=True, help_text='HSN code as per GST')
    gst_rate = models.DecimalField(max_digits=5, decimal_places=2, default=12.00, help_text='GST % for this item')

    def __str__(self):
        return f"{self.name} ({self.code})"