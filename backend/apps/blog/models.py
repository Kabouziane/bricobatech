from django.db import models
from django.utils.text import slugify


class BlogPost(models.Model):
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    excerpt = models.CharField(max_length=320)
    content = models.TextField()
    cover_image = models.CharField(max_length=255, blank=True)
    category = models.CharField(max_length=120, default="Conseils")
    tags = models.JSONField(default=list, blank=True)
    published_at = models.DateTimeField(null=True, blank=True)
    is_published = models.BooleanField(default=False)
    related_products = models.ManyToManyField("catalog.Product", blank=True, related_name="blog_posts")

    class Meta:
        ordering = ("-published_at", "title")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.title
