from django.urls import path
from . import views

urlpatterns = [
    path('', views.items_list, name='items'),
    path('add/', views.add_item, name='add_item'),
]
