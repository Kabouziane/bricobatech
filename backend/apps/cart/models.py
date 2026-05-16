from django.conf import settings
from django.db import models


class Cart(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="carts",
        null=True,
        blank=True,
    )
    session_key = models.CharField(max_length=80, blank=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def subtotal(self):
        return sum(item.total for item in self.items.select_related("product"))

    @property
    def vat_total(self):
        return sum(item.vat_amount for item in self.items.select_related("product"))

    @property
    def total(self):
        return self.subtotal

    def __str__(self) -> str:
        return f"Panier #{self.pk}"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey("catalog.Product", on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        unique_together = ("cart", "product")

    @property
    def total(self):
        return self.unit_price * self.quantity

    @property
    def vat_amount(self):
        rate = self.product.vat_rate / 100
        excl = self.total / (1 + rate)
        return self.total - excl

    def __str__(self) -> str:
        return f"{self.quantity} x {self.product}"
