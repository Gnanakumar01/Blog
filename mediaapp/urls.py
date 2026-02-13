from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='media_home'),
    path('<str:category>/', views.list_media, name='meida_list'),
]