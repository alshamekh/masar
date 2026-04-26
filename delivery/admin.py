from django.contrib import admin
from .models import Delivery

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ('car', 'delivered_to', 'status', 'delivered_at')
    search_fields = ('car__vin', 'delivered_to')
    list_filter = ('status', 'delivered_at')
