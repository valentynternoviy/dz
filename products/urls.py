from django.urls import path
from . import views

urlpatterns = [
    path('', views.categories_list, name='categories-list'),
    path('all/', views.ProductListView.as_view(), name='products-list'),
    path('create/', views.create_product, name='product-create'),

        path('<slug:slug>/', views.ProductDetailView.as_view(), name='product-detail'),
    
        path('update/<slug:slug>/', views.ProductUpdateView.as_view(), name='product-update'),

        path('delete/<slug:slug>/', views.ProductDeleteView.as_view(), name='product-delete'),
]