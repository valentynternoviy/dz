from django.contrib import admin
from .models import Category, Product # Імпортуємо наші моделі

# Реєструємо моделі в адмін-панелі
admin.site.register(Category)
admin.site.register(Product)