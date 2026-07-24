from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'variety', 'unit', 'price', 'min_order_qty', 'is_available')
    list_filter = ('is_available', 'unit')
    search_fields = ('name', 'variety')
    list_editable = ('price', 'is_available')
