from django.contrib import admin
from .models import Guest, Reservation, Move, Post

admin.site.register(Guest)
admin.site.register(Reservation)
admin.site.register(Move)
admin.site.register(Post)