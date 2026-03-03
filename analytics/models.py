from django.db import models
from django.contrib.auth.models import User

class PageVisit(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    page = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)

class GamePlay(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room_id = models.CharField(max_length=20)
    played_at = models.DateTimeField(auto_now_add=True)