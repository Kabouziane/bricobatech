from django.contrib import admin
from django.utils.html import format_html

from .models import Brand, Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "parent", "is_active", "sort_order")
    list_filter = ("is_active", "parent")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "image_preview",
        "name",
        "sku",
        "category",
        "price_incl_vat",
        "stock",
        "is_promo",
        "is_green_energy",
    )
    list_filter = (
        "category",
        "brand",
        "availability_status",
        "is_promo",
        "is_featured",
        "is_green_energy",
        "is_grant_eligible",
    )
    search_fields = ("name", "sku", "short_description", "brand__name")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Identification", {"fields": ("name", "slug", "sku", "category", "brand", "image")}),
        ("Descriptions", {"fields": ("short_description", "description")}),
        ("Prix et TVA", {"fields": ("price_excl_vat", "price_incl_vat", "vat_rate", "old_price_incl_vat")}),
        ("Disponibilité", {"fields": ("stock", "availability_status", "pickup_available", "delivery_available", "delivery_delay")}),
        ("Classification", {"fields": ("tags", "is_featured", "is_promo", "is_green_energy", "is_grant_eligible")}),
        ("Technique", {"fields": ("technical_specs", "weight", "dimensions", "warranty")}),
        ("Avis", {"fields": ("rating_average", "review_count")}),
        ("Dates", {"fields": ("created_at", "updated_at")}),
    )

    @admin.display(description="Image")
    def image_preview(self, obj):
        if not obj.image:
            return "-"
        return format_html('<img src="{}" alt="" style="width:48px;height:48px;object-fit:cover;border-radius:6px;">', obj.image)
