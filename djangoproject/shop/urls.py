from django.urls import path
from shop.views import *
urlpatterns = [
    path('', product_list, name='product_list'),
]