from django.contrib import admin
from .models import Playlist, PlaylistSong, History


admin.site.register([Playlist, PlaylistSong, History])