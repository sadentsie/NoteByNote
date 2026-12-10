from django.db import models
import uuid
from django.db import models
from users.models import Profile
from music.models import Song, Artist

class Playlist(models.Model):
    ###Clase que implementa las listas de reproducción
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable = False)
    name = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)
    id_user = models.ForeignKey(Profile, on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class PlaylistSong(models.Model):
    ###Clase que define qué canciones están en cada playlist
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable = False)
    id_song = models.ForeignKey(Song, on_delete=models.CASCADE)
    position = models.PositiveIntegerField()
    id_playlist = models.ForeignKey(Playlist, on_delete=models.CASCADE)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields = ["id_song", "id_playlist"],
                name = "unique_playlist"
            ),
            models.UniqueConstraint(
                fields = ["id_playlist", "position"],
                name = "unique_position"
            )
        ]

class History(models.Model):
    ###Clase que representa el historial de escucha de un usuario
    id = models.UUIDField(primary_key=True, editable = False, default = uuid.uuid4)
    id_user = models.ForeignKey(Profile, on_delete=models.CASCADE)
    id_song = models.ForeignKey(Song, on_delete=models.CASCADE)
    played_at = models.DateTimeField(auto_now_add=True)
