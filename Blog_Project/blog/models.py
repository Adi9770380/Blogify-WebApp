from django.db import models
from django.contrib.auth.models import User

class Blog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title=models.CharField(max_length=1000)
    content=models.TextField()
    slug=models.SlugField(max_length=1000)
    image=models.ImageField(upload_to="blog")
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title
    
    
# Create your models here.
