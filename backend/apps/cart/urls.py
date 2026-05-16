from django.urls import path

from .views import CartItemCreateView, CartItemUpdateDeleteView, CartView

urlpatterns = [
    path("cart/", CartView.as_view(), name="cart"),
    path("cart/items/", CartItemCreateView.as_view(), name="cart-items"),
    path("cart/items/<int:pk>/", CartItemUpdateDeleteView.as_view(), name="cart-item-detail"),
]
