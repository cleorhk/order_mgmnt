from django.contrib import admin
from .models import Product, Customer, Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'location', 'status', 'total', 'created_at')  # added location
    list_filter = ('status', 'created_at')
    search_fields = ('customer_name', 'location', 'notes')  # added location
    inlines = [OrderItemInline]
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_available')
    list_editable = ('price', 'is_available')

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'location')
    search_fields = ('name', 'phone', 'location')