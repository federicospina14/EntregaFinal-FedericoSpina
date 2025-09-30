from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField


class Post(models.Model):
    title = models.CharField(max_length=120)
    subtitle = models.CharField(max_length=200)
    content = RichTextField()
    image = models.FileField(upload_to='posts/', blank=True, null=True) # sin Pillow
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)


    def __str__(self):
        return self.title