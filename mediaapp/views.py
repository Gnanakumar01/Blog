from django.shortcuts import render
from .models import Media

def home(request):
    return render(request, 'mediaapp/home.html')

def list_media(request, category):
    if category == 'audio':
        media = Media.audio.all()
    elif category == 'video':
        media = Media.video.all()
    elif category == 'image':
        media = Media.Image.all()
    else:
        media = Media.objects.none()

    return render(request, 'mediaapp/media_list.html',{
        'media': media,
        'category': category.capitalize()
    })