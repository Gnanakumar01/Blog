from django.urls import path

from . import views


urlpatterns = [
    path('',  views.mainView, name= 'home'),
    # path('main/', views.mainView, name = 'main_page')

    path('create-post/', views.createPost, name='create_post'),
    path('posts/', views.postList, name='post_list'),
    path('edit-post/<int:id>/', views.editPost, name='edit_post'),
    path('delete-post/<int:id>/', views.deletePost, name='delete_post'),

    # Razorpay
    path("subscription/", views.subscription_view, name="subscription"),
    path("payment/<int:amount>/", views.payment_view, name="payment"),
    path("success/", views.success_view, name="success"),

]   