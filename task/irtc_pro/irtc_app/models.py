from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class userregister(models.Model):
    username=models.CharField(max_length=20)
    email=models.CharField(max_length=40)
    password=models.CharField(max_length=30)
