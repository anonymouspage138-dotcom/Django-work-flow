from django.db import models

# Create your models here.

class Testimony(models.Model):
    name = models.CharField(max_length=25)
    profession = models.CharField(max_length=25)
    image = models.ImageField(upload_to="testimony")
    feedback = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name 