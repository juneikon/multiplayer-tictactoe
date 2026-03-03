import random
from django.shortcuts import render
from .models import GameRoom

def create_room(request):
    room_id = str(random.randint(1000,9999))
    GameRoom.objects.create(
        room_id=room_id,
        player1=request.user
    )
    return render(request, "game/room.html", {"room_id": room_id})