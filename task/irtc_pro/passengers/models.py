from django.db import models

# Create your models here.
class passenger_details(models.Model):
    name=models.CharField(max_length=30)
    age=models.IntegerField()
    gender=models.CharField(max_length=20)
    berthpreference=models.CharField(max_length=20)