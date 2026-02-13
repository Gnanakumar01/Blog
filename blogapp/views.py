from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import PostForm
from .models import Post

# Create your views here.

def mainView(request):

    template = 'blogapp/main.html'
    context = {
        'current_page' : 'about',
    }


    return render(request, template_name=template, context=context)

#CRUD

def createPost(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            Post.objects.create(
                title=form.cleaned_data['title'],
                content=form.cleaned_data['content'],
                author=request.user   # logged-in author
            )
            return redirect('create_post')
        
    else:
        form = PostForm()
    return render(request, 'blogapp/create_post.html', {'form': form})

def postList(request):
    posts = Post.objects.filter(author=request.user, is_deleted=False)
    return render(request, 'blogapp/post_list.html', {'posts':posts})

def editPost(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == "POST":
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        post.save()
        return redirect("post_list")

    return render(request, 'blogapp/edit_post.html', {'post': post})   

def deletePost(request, id):
    post = get_object_or_404(Post, id=id, author=request.user)
    post.is_deleted = True
    post.save()
    return redirect('post_list')

# Razorpay

from django.shortcuts import render, redirect
from django.conf import settings
from django.core.mail import send_mail
import razorpay


def subscription_view(request):
    return render(request, "payments/subscription.html")


def payment_view(request, amount):
    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    payment = client.order.create({
        "amount": amount * 100,   # paisa
        "currency": "INR",
        "payment_capture": "1"
    })

    context = {
        "payment": payment,
        "amount": amount,
        "razorpay_key": settings.RAZORPAY_KEY_ID,
    }
    return render(request, "payments/payment.html", context)


def success_view(request):
    # send email
    send_mail(
        "Subscription Success",
        "Your subscription is activated successfully.",
        settings.EMAIL_HOST_USER,
        ["useremail@gmail.com"],
        fail_silently=False,
    )
    return render(request, "payments/success.html")

