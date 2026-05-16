from decimal import Decimal

from django.test import TestCase

from apps.catalog.models import Brand, Category, Product


class CartApiTests(TestCase):
    def setUp(self):
        category = Category.objects.create(name="Outillage", slug="outillage")
        brand = Brand.objects.create(name="AtelierOne", slug="atelierone")
        self.product = Product.objects.create(
            name="Perceuse test",
            slug="perceuse-test",
            sku="TEST-OUT",
            category=category,
            brand=brand,
            short_description="Produit de test",
            description="Description de test",
            price_excl_vat=Decimal("82.64"),
            price_incl_vat=Decimal("99.99"),
            vat_rate=Decimal("21.00"),
            stock=10,
        )

    def test_add_item_to_guest_cart(self):
        response = self.client.post(
            "/api/cart/items/",
            data={"product_slug": self.product.slug, "quantity": 2},
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 201)
        payload = response.json()
        self.assertEqual(payload["items"][0]["quantity"], 2)
