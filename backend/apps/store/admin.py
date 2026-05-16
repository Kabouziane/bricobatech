from django.contrib import admin

from .models import Store


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ("name", "address", "postal_code", "city", "phone", "email")
    search_fields = ("name", "address", "city", "email")
