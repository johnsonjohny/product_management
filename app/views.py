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
