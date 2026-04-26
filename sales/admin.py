from django.contrib import admin
from .models import Invoice

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'car', 'buyer_name', 'total_price', 'payment_type', 'status', 'created_at')
    search_fields = ('invoice_number', 'buyer_name', 'phone', 'car__vin')
    list_filter = ('payment_type', 'status', 'created_at')
