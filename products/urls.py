from django.urls import path
from . import views

urlpatterns = [
    # Головна сторінка нашого застосунку (.../products/)
    # Тепер вона буде показувати список КАТЕГОРІЙ
    path('', views.categories_list, name='categories-list'),

    # Нова сторінка для товарів (.../products/all/)
    path('all/', views.products_list, name='products-list'),
]