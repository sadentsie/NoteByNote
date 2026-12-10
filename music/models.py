from django.db import models
from users.models import Profile
import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser

class Artist(models.Model):
    ###Implementa la clase para los artistas
    id = models.UUIDField(primary_key= True, editable = False, default =uuid.uuid4)
    name = models.CharField(max_length=150)
    bio = models.TextField()
    image = models.ImageField(upload_to="artists/")
    def __str__(self):
        return self.name

class Album(models.Model):
    ###Implementa la clase para los álbumes
    id = models.UUIDField(primary_key= True, editable = False, default = uuid.uuid4)
    title = models.CharField(max_length=150)
    release_date = models.DateField()
    id_artist = models.ForeignKey(Artist, on_delete= models.CASCADE)
    cover = models.ImageField(upload_to="albums/")
    def __str__(self):
            return self.title

class Genre(models.Model):
    ###Implementa una clase para los géneros musicales
    id = models.UUIDField(primary_key=True, editable = False, default = uuid.uuid4)
    name = models.CharField(max_length=150, unique = True)
    def __str__(self):
                return self.name

class Song(models.Model):
    ###Implementa la clase para las canciones
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    title = models.CharField(max_length=150)
    duration = models.PositiveIntegerField()
    id_album = models.ForeignKey(Album, on_delete=models.CASCADE)
    id_genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    audio_file = models.FileField(upload_to="songs/")
    artists = models.ManyToManyField(Artist)
    def __str__(self):
                return self.title

