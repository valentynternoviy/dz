from django.urls import path
from . import views
from django.contrib.auth.decorators import login_required # <-- 1. Імпорт

urlpatterns = [
    path('', views.categories_list, name='categories-list'),
    path('all/', views.ProductListView.as_view(), name='products-list'),
    path('category/<slug:category_slug>/', views.CategoryProductListView.as_view(), name='products-by-category'),

    # Захищаємо сторінки, що вимагають входу
    
    # 2. Огортаємо обробники
    path('create/', login_required(views.create_product), name='product-create'),
    
    # DetailView 
    path('<slug:slug>/', views.ProductDetailView.as_view(), name='product-detail'),
    
    path('update/<slug:slug>/', login_required(views.ProductUpdateView.as_view()), name='product-update'),
    path('delete/<slug:slug>/', login_required(views.ProductDeleteView.as_view()), name='product-delete'),
]