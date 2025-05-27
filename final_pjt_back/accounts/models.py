from django.db import models
from django.contrib.auth.models import AbstractUser
from products.models import DepositProducts, SavingProducts
# Create your models here.

class User(AbstractUser):
    nickname=models.TextField(unique=True)
    def __str__(self):
        return self.nickname
    

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    risk_type = models.CharField(max_length=20)  
    preferred_bank = models.CharField(max_length=100)  
    age = models.PositiveIntegerField()
    asset = models.PositiveIntegerField()  
    salary = models.PositiveIntegerField()

    like_deposit_products = models.ManyToManyField(DepositProducts, blank=True, related_name='liked_by_users')
    like_saving_products = models.ManyToManyField(SavingProducts, blank=True, related_name='liked_by_users')