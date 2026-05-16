from django.contrib import admin

from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product_name_snapshot", "sku_snapshot", "quantity", "unit_price", "vat_rate", "total")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "delivery_method", "payment_status", "order_status", "total", "created_at")
    list_filter = ("delivery_method", "payment_status", "order_status", "created_at")
    search_fields = ("email", "phone", "items__product_name_snapshot")
    inlines = [OrderItemInline]
    readonly_fields = ("subtotal", "vat_total", "total", "created_at")
