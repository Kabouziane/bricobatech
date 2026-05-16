from rest_framework import serializers

from apps.catalog.serializers import ProductListSerializer

from .models import BlogPost


class BlogPostListSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = ["id", "title", "slug", "excerpt", "cover_image", "category", "tags", "published_at"]


class BlogPostDetailSerializer(BlogPostListSerializer):
    related_products = ProductListSerializer(many=True, read_only=True)

    class Meta(BlogPostListSerializer.Meta):
        fields = BlogPostListSerializer.Meta.fields + ["content", "related_products"]
