
from django.db import models
from django.db.models import F, Q


class OccupancySnapshot(models.Model):
    date = models.DateField(unique=True)
    occupied_count = models.PositiveSmallIntegerField()
    free_count = models.PositiveSmallIntegerField()
    is_sample = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["date"]
        constraints = [
            models.CheckConstraint(
                condition=Q(
                    occupied_count__gte=0,
                    occupied_count__lte=24,
                    free_count__gte=0,
                    free_count__lte=24,
                ) & Q(occupied_count=24 - F("free_count")),
                name="occupancy_counts_total_24",
            ),
        ]

    def __str__(self):
        return f"{self.date}: {self.occupied_count} occupied"
