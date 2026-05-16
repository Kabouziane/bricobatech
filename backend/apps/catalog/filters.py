import django_filters
from django.db.models import Q

from .models import Product


class ProductFilter(django_filters.FilterSet):
    categorie = django_filters.CharFilter(method="filter_category")
    category = django_filters.CharFilter(method="filter_category")
    price_min = django_filters.NumberFilter(field_name="price_incl_vat", lookup_expr="gte")
    price_max = django_filters.NumberFilter(field_name="price_incl_vat", lookup_expr="lte")
    marque = django_filters.CharFilter(field_name="brand__slug")
    brand = django_filters.CharFilter(field_name="brand__slug")
    promo = django_filters.BooleanFilter(field_name="is_promo")
    vedette = django_filters.BooleanFilter(field_name="is_featured")
    featured = django_filters.BooleanFilter(field_name="is_featured")
    energie_verte = django_filters.BooleanFilter(field_name="is_green_energy")
    green_energy = django_filters.BooleanFilter(field_name="is_green_energy")
    prime = django_filters.BooleanFilter(field_name="is_grant_eligible")
    availability = django_filters.CharFilter(field_name="availability_status")
    retrait = django_filters.BooleanFilter(field_name="pickup_available")
    livraison = django_filters.BooleanFilter(field_name="delivery_available")
    q = django_filters.CharFilter(method="filter_q")

    class Meta:
        model = Product
        fields = [
            "category",
            "categorie",
            "brand",
            "marque",
            "promo",
            "featured",
            "green_energy",
            "availability",
            "pickup_available",
            "delivery_available",
        ]

    def filter_q(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value)
            | Q(short_description__icontains=value)
            | Q(description__icontains=value)
            | Q(sku__icontains=value)
            | Q(brand__name__icontains=value)
            | Q(category__name__icontains=value)
        )

    def filter_category(self, queryset, name, value):
        return queryset.filter(Q(category__slug=value) | Q(category__parent__slug=value))
