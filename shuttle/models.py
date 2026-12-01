
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Shuttle(models.Model):
    class Status(models.TextChoices):
        IDLE = "idle", "Idle"
        MAINTENANCE = "maintenance", "Maintenance"
        OFFLINE = "offline", "Offline"

    shuttle_id = models.CharField(max_length=50, unique=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.IDLE,
    )
    battery_level = models.PositiveSmallIntegerField(
        default=100,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["shuttle_id"]

    def __str__(self):
        return self.shuttle_id
