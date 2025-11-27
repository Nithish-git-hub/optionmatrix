from django.db import models
# Create your models here.
class traindetails(models.Model):
    source=models.CharField(max_length=30)
    destination=models.CharField(max_length=30)
    date=models.DateTimeField()