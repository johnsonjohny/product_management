from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.product_create, name='product_create'),
    path('update/<int:id>/', views.update_product, name='update_product'),
]