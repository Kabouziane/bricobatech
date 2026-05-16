from decimal import Decimal

from django.test import TestCase

from apps.catalog.models import Brand, Category, Product


class ProductApiTests(TestCase):
    def setUp(self):
        category = Category.objects.create(name="Pompes à chaleur", slug="pompes-a-chaleur")
        subcategory = Category.objects.create(name="Air/eau", slug="air-eau", parent=category)
        brand = Brand.objects.create(name="BricobaTech", slug="bricobatech")
        Product.objects.create(
            name="Pompe à chaleur test",
            slug="pompe-test",
            sku="TEST-PAC",
            category=subcategory,
            brand=brand,
            short_description="Produit de test",
            description="Description de test",
            price_excl_vat=Decimal("826.45"),
            price_incl_vat=Decimal("999.00"),
            vat_rate=Decimal("21.00"),
            stock=3,
            is_green_energy=True,
        )

    def test_product_list_returns_seeded_item(self):
        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["results"][0]["sku"], "TEST-PAC")

    def test_parent_category_filter_includes_children(self):
        response = self.client.get("/api/products/", {"category": "pompes-a-chaleur"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["count"], 1)
