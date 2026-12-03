from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.product_create, name='product_create'),
    path('', views.product_list, name='product_list'),
]