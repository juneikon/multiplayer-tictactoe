from django.db import models
from django.contrib.auth.models import User

class GameRoom(models.Model):
    room_id = models.CharField(max_length=20, unique=True)
    player1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='player1')
    player2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='player2', null=True, blank=True)
    board_state = models.CharField(max_length=9, default="---------")  
    turn = models.CharField(max_length=1, default="X")
    status = models.CharField(max_length=20, default="waiting")

    def __str__(self):
        return self.room_id