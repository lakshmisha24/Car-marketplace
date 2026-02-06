from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('buyer', 'Buyer'),
        ('seller', 'Seller'),
    )
    
    # Override default fields
    email = models.EmailField(unique=True)  # Must be unique
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    
    # Use email instead of username for login
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']  # Username still required but not for login
    
    def __str__(self):
        return self.email