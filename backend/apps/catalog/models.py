from decimal import Decimal

from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        related_name="children",
        null=True,
        blank=True,
    )
    description = models.TextField(blank=True)
    image = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("sort_order", "name")
        verbose_name = "category"
        verbose_name_plural = "categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.name


class Brand(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ("name",)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.name


class Product(models.Model):
    class Availability(models.TextChoices):
        IN_STOCK = "in_stock", "En stock"
        LOW_STOCK = "low_stock", "Stock faible"
        OUT_OF_STOCK = "out_of_stock", "Rupture"
        ON_ORDER = "on_order", "Sur commande"

    name = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    sku = models.CharField(max_length=64, unique=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name="products")
    short_description = models.CharField(max_length=280)
    description = models.TextField()
    price_excl_vat = models.DecimalField(max_digits=10, decimal_places=2)
    price_incl_vat = models.DecimalField(max_digits=10, decimal_places=2)
    vat_rate = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("21.00"))
    old_price_incl_vat = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    stock = models.PositiveIntegerField(default=0)
    availability_status = models.CharField(
        max_length=24,
        choices=Availability.choices,
        default=Availability.IN_STOCK,
    )
    pickup_available = models.BooleanField(default=True)
    delivery_available = models.BooleanField(default=True)
    delivery_delay = models.CharField(max_length=80, default="2 à 4 jours ouvrables")
    technical_specs = models.JSONField(default=dict, blank=True)
    tags = models.JSONField(default=list, blank=True)
    image = models.CharField(max_length=255, blank=True)
    rating_average = models.DecimalField(max_digits=3, decimal_places=2, default=Decimal("0.00"))
    review_count = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    is_promo = models.BooleanField(default=False)
    is_green_energy = models.BooleanField(default=False)
    is_grant_eligible = models.BooleanField(default=False)
    weight = models.CharField(max_length=80, blank=True)
    dimensions = models.CharField(max_length=120, blank=True)
    warranty = models.CharField(max_length=120, default="2 ans")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-created_at", "name")
        indexes = [
            models.Index(fields=["slug"]),
            models.Index(fields=["sku"]),
            models.Index(fields=["is_promo", "is_green_energy"]),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 2
            while Product.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    @property
    def discount_percent(self) -> int | None:
        if not self.old_price_incl_vat or self.old_price_incl_vat <= self.price_incl_vat:
            return None
        discount = (self.old_price_incl_vat - self.price_incl_vat) / self.old_price_incl_vat
        return round(discount * 100)

    def get_absolute_url(self) -> str:
        return reverse("product-detail", kwargs={"slug": self.slug})

    def __str__(self) -> str:
        return self.name
