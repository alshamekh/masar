from django.contrib import admin
from .models import Car, CarMovement

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'year', 'vin', 'branch', 'zone', 'status', 'sale_type', 'price')
    search_fields = ('vin', 'plate_number', 'brand', 'model', 'color')
    list_filter = ('branch', 'zone', 'status', 'sale_type', 'year')

@admin.register(CarMovement)
class CarMovementAdmin(admin.ModelAdmin):
    list_display = ('car', 'action', 'created_at')
    search_fields = ('car__vin', 'note')
    list_filter = ('action', 'created_at')
