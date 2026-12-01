
from rest_framework import serializers
from .models import OccupancySnapshot


class OccupancySnapshotSerializer(serializers.ModelSerializer):
    class Meta:
        model = OccupancySnapshot
        fields = [
            "date",
            "occupied_count",
            "free_count",
            "is_sample",
        ]
