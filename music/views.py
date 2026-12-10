from django.shortcuts import render
from .models import Song

def home(request):
    songs = Song.objects.all()
    context = {
        "songs":songs
    }
    return render(request, "music/home.html", context)
