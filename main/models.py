from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Testimony(models.Model):
    name = models.CharField(max_length=25)
    profession = models.CharField(max_length=25)
    image = models.ImageField(upload_to="testimony")
    feedback = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name 


class Blog(models.Model):
        title = models.CharField(max_length=200)
        author = models.ForeignKey (User, default="EC", on_delete=models.SET_DEFAULT)
        image = models.ImageField(upload_to="blog/")
        content = models.TextField()
        created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return self.title
        
class Comment(models.Model):
      blog = models.ForeignKey(Blog, related_name="comments", on_delete=models.CASCADE)
      name = models.CharField(max_length=100)
      email = models.EmailField(blank=True)
      body = models.TextField()
      created_at = models.DateTimeField(auto_now_add=True)

      class Meta: 
            ordering = ['created_at']

      def __str__(self):
        return f"comment by {self.name} on {self.blog}"




class Contact(models.Model):
     full_name = models.CharField(max_length=100)
     email = models.EmailField()
     subjects = models.CharField(max_length=200)
     message = models.TextField()
     created_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
         return self.full_name
     
     
     
      
      

    
