from django.db import models
from django.utils.timezone import now
from django.contrib.auth.models import User
from cars.models import Car

class Customer(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name

class Delivery(models.Model):
    STATUS_CHOICES = [
        ("pending", "قيد الانتظار"),
        ("delivered", "تم التسليم"),
        ("cancelled", "ملغي"),
    ]

    car = models.OneToOneField(Car, on_delete=models.PROTECT)
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    delivered_to = models.CharField(max_length=255, blank=True)

    invoice_number = models.CharField(max_length=100, blank=True)

    created_at = models.DateTimeField(default=now)
    delivered_at = models.DateTimeField(null=True, blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.invoice_number or str(self.id)
