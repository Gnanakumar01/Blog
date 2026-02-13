from django.db import models
from .managers import MediaManager

# Model
class Media(models.Model):

    MEDIA_TYPES = (
        ('Audio', 'Audio'),
        ('Video', 'Video'),
        ('Image', 'Image'),
    )

    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20)        # Audio / Video / Image
    format = models.CharField(max_length=10)      # mp3, mp4, jpg, etc.
    size = models.FloatField(help_text="Size in MB")
    duration_secs = models.IntegerField(default=0)

    # Default manager
    objects = models.Manager()
    audio = MediaManager('Audio')
    video = MediaManager('Video')
    image = MediaManager('Image')

    def __str__(self):
        return self.name
