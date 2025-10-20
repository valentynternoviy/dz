from django.shortcuts import render
from .models import Category, Product # Імпортуємо обидві моделі

# Ця функція буде обробляти сторінку категорій
def categories_list(request):
    # Беремо всі категорії з бази даних
    categories = Category.objects.all()
    # "Малюємо" HTML-шаблон, передаючи йому список категорій
    return render(request, 'products/categories.html', {'categories': categories})

# Ця функція буде обробляти сторінку товарів
def products_list(request):
    # Беремо всі товари з бази даних
    products = Product.objects.all()
    # "Малюємо" HTML-шаблон, передаючи йому список товарів
    return render(request, 'products/products_list.html', {'products': products})