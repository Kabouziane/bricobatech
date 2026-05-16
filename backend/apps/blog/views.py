from django.utils import timezone
from rest_framework import viewsets

from .models import BlogPost
from .serializers import BlogPostDetailSerializer, BlogPostListSerializer


class BlogPostViewSet(viewsets.ReadOnlyModelViewSet):
    lookup_field = "slug"

    def get_queryset(self):
        return (
            BlogPost.objects.filter(is_published=True, published_at__lte=timezone.now())
            .prefetch_related("related_products__category", "related_products__brand")
            .order_by("-published_at")
        )

    def get_serializer_class(self):
        if self.action == "retrieve":
            return BlogPostDetailSerializer
        return BlogPostListSerializer
