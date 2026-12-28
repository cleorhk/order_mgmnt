from django.contrib import admin
from .models import Product, Customer, Order, OrderItem, Rider

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

@admin.register(Rider)
class RiderAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'motorcycle_plate', 'is_available')
    list_filter = ('is_available',)
    search_fields = ('name', 'phone', 'motorcycle_plate')
    list_editable = ('is_available',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'location', 'rider', 'status', 'total', 'created_at')
    list_filter = ('status', 'created_at', 'rider')
    search_fields = ('customer_name', 'location', 'notes')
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