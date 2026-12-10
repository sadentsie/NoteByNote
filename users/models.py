from django.db import models
import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser


class Profile(AbstractUser):
    ###Crea la clase del usuario
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable = False)
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add = True)

class Follows(models.Model):
    ###Implementa la clase para representar el seguimiento entre usuarios y artistas
    id = models.UUIDField(primary_key=True, editable = False, default=uuid.uuid4)
    id_user = models.ForeignKey(Profile, on_delete=models.CASCADE)
    id_artist = models.ForeignKey("music.Artist", on_delete=models.CASCADE)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields= ["id_user", "id_artist"],
                name = "unique_follow"
            )
        ]