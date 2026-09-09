from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from rest_framework.authtoken.models import Token

class Guest(models.Model):
    name = models.CharField(max_length=15)
    phone = models.CharField(max_length=10)

class Move(models.Model): 
    hall = models.CharField(max_length=15)
    move = models.CharField(max_length=15)
    date = models.DateField(auto_now_add=True)


class Reservation(models.Model):
    guest = models.ForeignKey(Guest, related_name='reservation', on_delete=models.CASCADE)
    hall = models.ForeignKey(Move, related_name='reservation', on_delete=models.CASCADE)

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    titele = models.CharField(max_length=50)
    body = models.TextField()

receiver(post_save, sender=settings.AUTH_USER_MODEL)
def Token_Create(sender, instans, create, **kwarg):
    if create:
        Token.objects.create(User=instans)