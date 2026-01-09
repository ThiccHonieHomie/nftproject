from django.db import models
from django.core.validators import MinLengthValidator

# Create your models here.
class User(models.Model):
    is_logged = models.BooleanField(default=False)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100, validators=[MinLengthValidator(8)], blank=False)
    email = models.EmailField(max_length=100, unique=True)
    
    def __str__(self):
        return self.username