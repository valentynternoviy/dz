from django.shortcuts import render, redirect
from .models import Product, Category
from .forms import ProductForm
from django.views.generic import ListView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.utils.text import slugify

# --- CREATE (Створення) ---
def create_product(request):
    error = ''
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            new_product = form.save(commit=False)
            new_product.slug = slugify(new_product.title)
            new_product.save()
            return redirect("products-list")
        else:
            error = "Перевірте дані"
    form = ProductForm()
    data = {'form': form, 'error': error}
    return render(request, 'products/create_product.html', data)
    
# --- READ (List View - Читання списку) ---
class ProductListView(ListView):
    model = Product
    template_name = 'products/products_list.html'
    context_object_name = 'products'
    paginate_by = 5
    ordering = ['title']

# --- READ (Detail View - Читання одного об'єкта) ---
class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/detail_view.html'
    context_object_name = 'product'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

# --- UPDATE (Оновлення) ---
class ProductUpdateView(UpdateView):
    model = Product
    template_name = 'products/update.html'
    form_class = ProductForm
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def form_valid(self, form):
        updated_product = form.save(commit=False)
        updated_product.slug = slugify(updated_product.title)
        updated_product.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('product-detail', kwargs={'slug': self.object.slug})

# --- DELETE (Видалення) ---
class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'products/delete.html'
    context_object_name = 'product'
    success_url = reverse_lazy('products-list')
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

# --- Обробник для списку категорій ---
def categories_list(request):
    categories = Category.objects.all()
    return render(request, 'products/categories.html', {'categories': categories})

# --- НОВИЙ КЛАС ДЛЯ ФІЛЬТРАЦІЇ ---
# (Його ви, ймовірно, і пропустили)
class CategoryProductListView(ListView):
    model = Product
    template_name = 'products/products_list.html' # Використовуємо старий шаблон!
    context_object_name = 'products'
    paginate_by = 5

    def get_queryset(self):
        # Ця функція фільтрує товари за категорією
        category_slug = self.kwargs['category_slug']
        category = Category.objects.get(slug=category_slug)
        return Product.objects.filter(category=category).order_by('title')