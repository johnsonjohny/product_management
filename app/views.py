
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
