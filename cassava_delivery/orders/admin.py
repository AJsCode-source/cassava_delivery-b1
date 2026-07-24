from django.contrib import admin
from .models import Order, OrderItem, Driver


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product', 'product_name', 'unit', 'unit_price', 'quantity', 'line_total')

    def line_total(self, obj):
        return obj.line_total


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'phone', 'status', 'driver', 'total_price', 'created_at')
    list_filter = ('status', 'driver')
    search_fields = ('customer_name', 'phone', 'email', 'delivery_address')
    list_editable = ('status', 'driver')
    inlines = [OrderItemInline]
    readonly_fields = ('subtotal', 'total_price', 'created_at', 'updated_at')


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'vehicle_plate', 'truck_capacity_kg', 'is_active')
    list_filter = ('is_active',)
