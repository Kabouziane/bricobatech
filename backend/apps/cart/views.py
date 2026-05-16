from rest_framework import generics, permissions, response, status, views

from .models import Cart, CartItem
from .serializers import CartItemSerializer, CartSerializer


def get_or_create_cart(request) -> Cart:
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return cart
    if not request.session.session_key:
        request.session.create()
    cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key, user=None)
    return cart


class CartView(views.APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        cart = get_or_create_cart(request)
        serializer = CartSerializer(cart)
        return response.Response(serializer.data)


class CartItemCreateView(generics.CreateAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = CartItemSerializer

    def create(self, request, *args, **kwargs):
        cart = get_or_create_cart(request)
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.validated_data["product"]
        quantity = serializer.validated_data.get("quantity", 1)
        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={"quantity": quantity, "unit_price": product.price_incl_vat},
        )
        if not created:
            item.quantity += quantity
            item.save(update_fields=["quantity"])
        return response.Response(CartSerializer(cart).data, status=status.HTTP_201_CREATED)


class CartItemUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = CartItemSerializer

    def get_queryset(self):
        cart = get_or_create_cart(self.request)
        return CartItem.objects.filter(cart=cart)

    def update(self, request, *args, **kwargs):
        item = self.get_object()
        quantity = max(1, int(request.data.get("quantity", item.quantity)))
        item.quantity = quantity
        item.save(update_fields=["quantity"])
        return response.Response(CartSerializer(item.cart).data)

    def destroy(self, request, *args, **kwargs):
        item = self.get_object()
        cart = item.cart
        item.delete()
        return response.Response(CartSerializer(cart).data)
