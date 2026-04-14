from django.db import models

# Create your models here.
class Login(models.Model): 
    email = models.EmailField(unique=True, max_length=225)
    password = models.CharField(max_length=100)