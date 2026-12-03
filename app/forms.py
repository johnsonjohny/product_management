from django import forms
from .models import product

class ProductForm(forms.ModelForm):

    class Meta:
        model = product
        fields = ['product_name', 'category', 'price', 'quantity']
