from django.db import models

class Category(models.Model):
    title = models.CharField(max_length=250)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): # <-- ДОДАЙ ЦЕЙ МЕТОД
        return self.title

class Product(models.Model):
    title = models.CharField(max_length=255)
    # 1. Додаємо нове поле slug
    slug = models.SlugField(default='', null=False)
    price = models.FloatField()
    product_qty = models.IntegerField()
    reviews_qty = models.IntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    # 2. Додаємо клас Meta [cite: 199-201, 204-207]
    class Meta:
        ordering = ('title', ) # Сортування за назвою [cite: 200, 205]
        verbose_name = 'Товар' # Назва в однині [cite: 200, 206]
        verbose_name_plural = 'Товари' # Назва в множині [cite: 200, 207]