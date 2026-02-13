from django.db import models

class MediaManager(models.Manager):
    def __init__ (self, media_type, *args, **kwargs):
        super(). __init__(*args, **kwargs)
        self.media_type =media_type
    
    def get_queryset(self):
        return super().get_queryset().filter(type=self.media_type)
    