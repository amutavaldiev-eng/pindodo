from django.db import models
from accaunt.models import CustomUser


class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name


class Product(models.Model):
    seller = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    real_price = models.DecimalField(max_digits=10,decimal_places=2)
    group_price = models.DecimalField(max_digits=10,decimal_places=2)
    min_participants = models.PositiveIntegerField(default=2)
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.name


class GroupDeal(models.Model):
    STATUS = [
        ('open','Open'),
        ('success','Success'),
        ('failed','Failed'),
    ]
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    creator = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS,default='open')
    deadline = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.product.name


class Participation(models.Model):
    deal = models.ForeignKey(GroupDeal, on_delete=models.CASCADE)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    joined_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.user.username


class Order(models.Model):
    STATUS = [
        ('pending','Pending'),
        ('cancelled','Cancelled'),
    ]
    DELIVERY = [
        ('pickup','Pickup'),
        ('receipt','Payment on receipt'),
    ]
    participation = models.OneToOneField(Participation,on_delete=models.CASCADE)
    total_price = models.DecimalField(max_digits=10,decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS, default='pending')
    delivery_type = models.CharField(max_length=10,choices=DELIVERY)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Order - {self.participation.user.username}"
