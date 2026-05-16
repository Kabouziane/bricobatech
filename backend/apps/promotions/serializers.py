from rest_framework import serializers

from apps.catalog.serializers import CategorySummarySerializer, ProductListSerializer

from .models import Promotion


class PromotionSerializer(serializers.ModelSerializer):
    products = ProductListSerializer(many=True, read_only=True)
    categories = CategorySummarySerializer(many=True, read_only=True)
    is_running = serializers.BooleanField(read_only=True)

    class Meta:
        model = Promotion
        fields = [
            "id",
            "title",
            "slug",
            "description",
            "discount_type",
            "discount_value",
            "starts_at",
            "ends_at",
            "is_active",
            "is_running",
            "products",
            "categories",
        ]
