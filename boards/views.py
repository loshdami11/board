from django.shortcuts import render
from .models import Board

def home(request):
    all_messages = Board.objects.all()
    return render(request, 'boards/home.html', {'all_messages': all_messages})