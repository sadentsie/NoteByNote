from django.contrib import admin
from .models import Artist, Genre, Song, Album
from django.contrib import admin


admin.site.register(Artist)
admin.site.register(Album)
admin.site.register(Song)
admin.site.register(Genre)

