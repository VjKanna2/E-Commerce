from django.db import models
from django.contrib.auth.models import User
import datetime
import os

def getFileName(request, filename):
    dt_now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_filename = "%s %s" % (dt_now, filename)
    return os.path.join('uploads/', new_filename)

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    image = models.ImageField(upload_to=getFileName, null=True, blank=True)
    description = models.TextField(max_length=600, null=False, blank=False)
    status = models.BooleanField(default=False, help_text='0 - Show, 1 - Hidden')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, null=False, blank=False)
    seller = models.CharField(max_length=100, null=False, blank=False)
    quantity = models.IntegerField(null=False, blank=False)
    original_price = models.FloatField(null=False, blank=False)
    selling_price = models.FloatField(null=False, blank=False)
    product_image = models.ImageField(upload_to=getFileName, null=True, blank=True)
    description = models.TextField(max_length=600, null=False, blank=False)
    status = models.BooleanField(default=False, help_text='0 - Show, 1 - Hidden')
    trending = models.BooleanField(default=False, help_text='0 - Hidden, 1 - Trending')
    created_at = models.DateTimeField(auto_now_add=True)

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_price(self):
        return self.quantity * self.product.selling_price
    
class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)