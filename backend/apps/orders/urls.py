from django.urls import path

from .views import CheckoutView, OrderDetailView, OrderListCreateView

urlpatterns = [
    path("orders/", OrderListCreateView.as_view(), name="orders"),
    path("orders/<int:pk>/", OrderDetailView.as_view(), name="order-detail"),
    path("orders/checkout/", CheckoutView.as_view(), name="checkout"),
]
