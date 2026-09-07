from django.db import models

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