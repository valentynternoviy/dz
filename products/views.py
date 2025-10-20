from django.http import HttpResponse
from .models import Category # Імпортуємо нашу модель

def index(request):
    # 1. Отримуємо всі об'єкти (записи) з таблиці Category
    categories = Category.objects.all()

    # 2. Створюємо рядок, де кожна категорія буде з нового рядка (через <br>)
    response_string = '<br>'.join([str(category) for category in categories])

    # 3. Повертаємо цей рядок як HTML-відповідь
    return HttpResponse(response_string)