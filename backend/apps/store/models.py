from django.db import models


class Store(models.Model):
    name = models.CharField(max_length=160)
    address = models.CharField(max_length=220)
    city = models.CharField(max_length=120)
    postal_code = models.CharField(max_length=16)
    country = models.CharField(max_length=80, default="Belgique")
    phone = models.CharField(max_length=40)
    email = models.EmailField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    opening_hours = models.JSONField(default=dict)

    class Meta:
        verbose_name = "store"
        verbose_name_plural = "stores"

    def __str__(self) -> str:
        return self.name
