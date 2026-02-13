from django.urls import path
from . import views

urlpatterns = [
    path('employee/', views.employee_home, name='employee_home'),
    path('<str:field>/<str:lookup>/', views.employee_search, name='employee_search'),
]
