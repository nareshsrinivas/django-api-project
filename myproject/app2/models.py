from django.db import models

# Create your models here.

class Login(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=128)  # For hashed passwords or longer values
    number = models.CharField(max_length=15)     # Allow for country codes

    def __str__(self):
        return self.username

