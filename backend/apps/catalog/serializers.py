from rest_framework import serializers

from .models import Brand, Category, Product


class CategorySerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()
    product_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "slug",
            "parent",
            "description",
            "image",
            "is_active",
            "sort_order",
            "children",
            "product_count",
        ]

    def get_children(self, obj):
        children = obj.children.filter(is_active=True)
        return CategorySummarySerializer(children, many=True).data


class CategorySummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug", "description", "image"]


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ["id", "name", "slug", "description"]


class ProductListSerializer(serializers.ModelSerializer):
    category = CategorySummarySerializer()
    brand = BrandSerializer()
    discount_percent = serializers.IntegerField(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "slug",
            "sku",
            "category",
            "brand",
            "short_description",
            "price_excl_vat",
            "price_incl_vat",
            "vat_rate",
            "old_price_incl_vat",
            "discount_percent",
            "stock",
            "availability_status",
            "pickup_available",
            "delivery_available",
            "delivery_delay",
            "tags",
            "image",
            "rating_average",
            "review_count",
            "is_featured",
            "is_promo",
            "is_green_energy",
            "is_grant_eligible",
            "weight",
            "dimensions",
            "warranty",
        ]


class ProductDetailSerializer(ProductListSerializer):
    class Meta(ProductListSerializer.Meta):
        fields = ProductListSerializer.Meta.fields + [
            "description",
            "technical_specs",
            "created_at",
            "updated_at",
        ]
