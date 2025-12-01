from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    title = models.CharField(max_length=250)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Product(models.Model):
    title = models.CharField(max_length=255)

    slug = models.SlugField(default="", null=False)
    price = models.FloatField()
    product_qty = models.IntegerField()
    reviews_qty = models.IntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):

        if not self.slug:
            base = slugify(self.title)
            slug = base
            counter = 1
            # from django.db.models import Q
            while Product.objects.filter(slug=slug).exists():
                slug = f"{base}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    # 2. Додаємо клас Meta [cite: 199-201, 204-207]
    class Meta:
        ordering = ("title",)  # Сортування за назвою [cite: 200, 205]
        verbose_name = "Товар"  # Назва в однині [cite: 200, 206]
        verbose_name_plural = "Товари"  # Назва в множині [cite: 200, 207]
