from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProductForm
from .models import product


def product_list(request):
    products = product.objects.order_by("id")
    return render(request, "app/product_list.html", {"products": products})


def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfully.")
            return redirect("product_list")
    else:
        form = ProductForm()

    return render(request, "app/product_form.html", {"form": form, "title": "Add product"})


def update_product(request, id):
    item = get_object_or_404(product, id=id)
    if request.method == "POST":
        form = ProductForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully.")
            return redirect("product_list")
    else:
        form = ProductForm(instance=item)

    return render(request, "app/product_form.html", {"form": form, "title": "Update product"})


def delete_product(request, id):
    item = get_object_or_404(product, id=id)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Product deleted successfully.")
        return redirect("product_list")

    return render(request, "app/product_confirm_delete.html", {"item": item})
