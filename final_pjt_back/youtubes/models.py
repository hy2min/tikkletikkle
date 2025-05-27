from django.db import models
from django.conf import settings
# Create your models here.

class Youtube(models.Model):
    user=models.ManyToManyField(settings.AUTH_USER_MODEL,related_name='saved_video')
    videoid=models.TextField()
    title=models.TextField()
    thumbnails=models.TextField()
    urls=models.TextField()
    