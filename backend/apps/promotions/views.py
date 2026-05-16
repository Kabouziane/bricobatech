from django.utils import timezone
from rest_framework import viewsets

from .models import Promotion
from .serializers import PromotionSerializer


class PromotionViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = PromotionSerializer
    lookup_field = "slug"

    def get_queryset(self):
        now = timezone.now()
        return (
            Promotion.objects.filter(is_active=True, starts_at__lte=now, ends_at__gte=now)
            .prefetch_related("products__category", "products__brand", "categories")
            .order_by("-starts_at")
        )
