from rest_framework import response, viewsets

from .models import Store
from .serializers import StoreSerializer


class StoreViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer

    def list(self, request, *args, **kwargs):
        store = self.get_queryset().first()
        if not store:
            return response.Response({})
        return response.Response(self.get_serializer(store).data)
