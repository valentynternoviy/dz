from .models import Product
from django.forms import ModelForm, TextInput, Select

class ProductForm(ModelForm):
    class Meta:
        model = Product
        # Тут НЕМАЄ 'reviews_qty'
        fields = ['title', 'price', 'product_qty', 'category']
        
        widgets = {
            'title': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Назва товару',
            }),
            'price': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ціна товару',
            }),
            'product_qty': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Кількість товару'
            }),
            
            'category': Select(attrs={
                'class': 'form-control',
            })
        }