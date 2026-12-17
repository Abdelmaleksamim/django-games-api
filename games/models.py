from django.db import models


class Game(models.Model):
    name = models.CharField(max_length=200)
    release_date = models.DateField()
    game_category = models.CharField(max_length=200)
    played = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name