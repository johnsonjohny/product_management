from django.shortcuts import render, redirect, get_list_or_404
from django.contrib import messages
from .models import product

# Create your views here.
#  read/search/filter
from django.shortcuts import render, redirect,get_list_or_404
from django.contrib import messages
from .models import product

# Create your views here.
def product_list(request):
    products = product.objects.all():
    search = request.GET.get('search')
    if search:
        products = products.filter(name__icontains=search)
    category = request.GET.get('category')
    return render(request, 'product_list.html', {
        'products': products,
        'search': search,
        'category': category, 
    })