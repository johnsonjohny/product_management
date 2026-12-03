<<<<<<< HEAD
from django.shortcuts import render, redirect, get_object_or_404
from .models import product


def update_product(request, id):

    data = get_object_or_404(product, id=id)

    if request.method == 'POST':

        data.product_name = request.POST.get('product_name')
        data.category = request.POST.get('category')
        data.price = request.POST.get('price')
        data.quantity = request.POST.get('quantity')

        data.save()

        return redirect('view_product')

    return render(request, 'update_product.html', {'data': data})
=======

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Product


def delete_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('product_list')

    return render(request, 'products/delete_confirm.html', {
        'product': product
    })
>>>>>>> b9eca13556570ae95cb6734a40f21abbb51fbafc
