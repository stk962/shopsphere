from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Product(models.Model):
    pname = models.CharField(max_length=30)
    pdesc = models.CharField(max_length=30)
    price = models.IntegerField()
    pcategory = models.CharField(max_length=30)
    trending = models.BooleanField(default=False)
    offer = models.BooleanField(default=False)
    is_delete = models.BooleanField(default=False)
    pimage = models.ImageField(upload_to='uploads/',default='Default.jpg')


class CartModel(models.Model):
    pname = models.CharField(max_length=30)
    price = models.IntegerField()
    pcategory = models.CharField(max_length=30)
    quantity = models.IntegerField()
    total_price = models.IntegerField()
    host = models.ForeignKey(User,on_delete=models.CASCADE)