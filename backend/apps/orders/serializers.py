from decimal import Decimal

from django.db import transaction
from rest_framework import serializers

from apps.cart.models import Cart, CartItem

from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = [
            "id",
            "product_name_snapshot",
            "sku_snapshot",
            "quantity",
            "unit_price",
            "vat_rate",
            "total",
        ]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            "id",
            "email",
            "phone",
            "billing_address",
            "shipping_address",
            "delivery_method",
            "payment_status",
            "order_status",
            "subtotal",
            "vat_total",
            "total",
            "items",
            "created_at",
        ]
        read_only_fields = ["payment_status", "order_status", "subtotal", "vat_total", "total", "created_at"]


class CheckoutSerializer(serializers.Serializer):
    cart_id = serializers.IntegerField(required=False)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=40)
    billing_address = serializers.JSONField()
    shipping_address = serializers.JSONField()
    delivery_method = serializers.ChoiceField(choices=Order.DeliveryMethod.choices)

    def validate(self, attrs):
        request = self.context["request"]
        cart = None
        if attrs.get("cart_id"):
            cart = Cart.objects.filter(pk=attrs["cart_id"]).first()
        if cart is None and request.user.is_authenticated:
            cart = Cart.objects.filter(user=request.user).first()
        if cart is None and request.session.session_key:
            cart = Cart.objects.filter(session_key=request.session.session_key, user=None).first()
        if cart is None or not cart.items.exists():
            raise serializers.ValidationError("Le panier est vide.")
        attrs["cart"] = cart
        return attrs

    @transaction.atomic
    def create(self, validated_data):
        cart = validated_data.pop("cart")
        request = self.context["request"]
        items = list(cart.items.select_related("product"))
        subtotal = sum((item.total for item in items), Decimal("0.00"))
        vat_total = sum((item.vat_amount for item in items), Decimal("0.00"))
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            subtotal=subtotal,
            vat_total=vat_total,
            total=subtotal,
            **validated_data,
        )
        for item in items:
            product = item.product
            OrderItem.objects.create(
                order=order,
                product=product,
                product_name_snapshot=product.name,
                sku_snapshot=product.sku,
                quantity=item.quantity,
                unit_price=item.unit_price,
                vat_rate=product.vat_rate,
                total=item.total,
            )
            product.stock = max(0, product.stock - item.quantity)
            product.save(update_fields=["stock"])
        CartItem.objects.filter(cart=cart).delete()
        return order
