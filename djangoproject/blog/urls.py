from django.urls import path
from blog.views import *
urlpatterns = [
    path('', post_list, name='post_list'),  
]