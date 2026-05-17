from django.db.models import Count
from rest_framework import decorators, response, viewsets

from .filters import ProductFilter
from .models import Brand, Category, Product
from .serializers import (
    BrandSerializer,
    CategorySerializer,
    ProductDetailSerializer,
    ProductListSerializer,
)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = CategorySerializer
    lookup_field = "slug"

    def get_queryset(self):
        return (
            Category.objects.filter(is_active=True)
            .select_related("parent")
            .prefetch_related("children")
            .annotate(product_count=Count("products"))
        )


class BrandViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    lookup_field = "slug"


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    lookup_field = "slug"
    filterset_class = ProductFilter
    search_fields = ["name", "short_description", "description", "sku", "brand__name"]
    ordering_fields = [
        "price_incl_vat",
        "created_at",
        "rating_average",
        "review_count",
        "old_price_incl_vat",
    ]

    def get_queryset(self):
        queryset = Product.objects.select_related("category", "brand").all()
        sort = self.request.query_params.get("sort")
        if sort == "prix-asc":
            return queryset.order_by("price_incl_vat")
        if sort == "prix-desc":
            return queryset.order_by("-price_incl_vat")
        if sort == "nouveaute":
            return queryset.order_by("-created_at")
        if sort == "promo":
            return queryset.order_by("-is_promo", "price_incl_vat")
        if sort == "mieux-notes":
            return queryset.order_by("-rating_average", "-review_count")
        return queryset.order_by("-is_featured", "-is_promo", "name")

    def get_serializer_class(self):
        if self.action == "retrieve":
            return ProductDetailSerializer
        return ProductListSerializer

    @decorators.action(detail=False, methods=["get"])
    def featured(self, request):
        products = self.filter_queryset(self.get_queryset().filter(is_featured=True))
        page = self.paginate_queryset(products)
        serializer = self.get_serializer(page or products, many=True)
        return self.get_paginated_response(serializer.data) if page is not None else response.Response(serializer.data)

    @decorators.action(detail=False, methods=["get"])
    def promos(self, request):
        products = self.filter_queryset(self.get_queryset().filter(is_promo=True))
        page = self.paginate_queryset(products)
        serializer = self.get_serializer(page or products, many=True)
        return self.get_paginated_response(serializer.data) if page is not None else response.Response(serializer.data)

    @decorators.action(detail=False, methods=["get"], url_path="green-energy")
    def green_energy(self, request):
        products = self.filter_queryset(self.get_queryset().filter(is_green_energy=True))
        page = self.paginate_queryset(products)
        serializer = self.get_serializer(page or products, many=True)
        return self.get_paginated_response(serializer.data) if page is not None else response.Response(serializer.data)


@decorators.api_view(["GET"])
def search(request):
    q = request.query_params.get("q", "")
    products = Product.objects.select_related("category", "brand")
    if q:
        products = ProductFilter({"q": q}, queryset=products).qs
    serializer = ProductListSerializer(products[:24], many=True)
    return response.Response({"q": q, "results": serializer.data})
