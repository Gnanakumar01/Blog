from django import forms
from .models import Post

from django.contrib.auth.models import User

BOOTSTRAP_ATTRS = {
    'class' : 'form=control'
}

class PostForm(forms.Form):
    title = forms.CharField(max_length = 200, label="Post Title")
    content = forms.CharField(widget= forms.Textarea,label="Content")

    class Meta:
        model = Post
        fields = ['title', 'content']
