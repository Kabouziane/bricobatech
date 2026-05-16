from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import BlogPostViewSet

router = DefaultRouter()
router.register("blog", BlogPostViewSet, basename="blog")

urlpatterns = [path("", include(router.urls))]
