from django.db import models

class Vendor(models.Model):
    name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    outstanding_due = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    gstin = models.CharField(max_length=15, blank=True, help_text="Vendor's GSTIN (optional)")
    state = models.CharField(max_length=2, blank=True, help_text='State code (e.g. KA)')

    def __str__(self):
        return self.name
