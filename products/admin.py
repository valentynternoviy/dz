from django.contrib import admin
from .models import Category, Product

# Реєструємо Category
admin.site.register(Category)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Які колонки показувати у списку [cite: 219, 226]
    list_display = ("title", "price", "category")
    # Фільтри збоку [cite: 220, 228]
    list_filter = ("category", "price")
    # Дозволити редагувати ціну прямо зі списку [cite: 221, 229]
    list_editable = ("price",)
    # Авто-заповнення slug з поля title [cite: 217-218, 227]
    prepopulated_fields = {"slug": ("title",)}
