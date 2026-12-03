from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.product_create, name='product_create'),
    path('', views.product_list, name='product_list'),
    path('update/<int:id>/', views.update_product, name='update_product'),
    path('delete/<int:id>/', views.delete_product, name='delete_product'),
]
