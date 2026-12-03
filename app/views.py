from django.shortcuts import render

<<<<<<< HEAD
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .forms import ProductForm
from .models import Product


def product_list(request):
    products = Product.objects.order_by("id")
    return render(request, "app/product_list.html", {"products": products})


def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfully!")
            return redirect("product_list")
    else:
        form = ProductForm()

    return render(request, "app/product_form.html", {"form": form})


def delete_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('product_list')

    return render(request, 'products/delete_confirm.html', {
        'product': product
    })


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