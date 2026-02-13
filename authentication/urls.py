from django.urls import path

from .views import UserRegisterView, UserLoginView

urlpatterns = [
    # Authentication 

    path('Register/', UserRegisterView.as_view(), name='signup'),
    path('Login/', UserLoginView.as_view(), name='signin')
]   