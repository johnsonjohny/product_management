from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.product_create, name='product_create'),
     path('delete/<int:id>/', views.delete_product, name='delete_product'),
]