
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from dashboard.models import OccupancySnapshot


class Command(BaseCommand):
    help = "Seed seven days of clearly labelled sample occupancy history."

    def handle(self, *args, **options):
        today = timezone.localdate()

        # Illustrative demo values, not actual historical measurements.
        sample_occupancy = [8, 10, 9, 12, 14, 11, 13]

        created_count = 0

        for days_ago, occupied in enumerate(reversed(sample_occupancy)):
            snapshot_date = today - timedelta(days=days_ago)

            _, created = OccupancySnapshot.objects.get_or_create(
                date=snapshot_date,
                defaults={
                    "occupied_count": occupied,
                    "free_count": 24 - occupied,
                    "is_sample": True,
                },
            )

            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Dashboard seeding complete. Created {created_count} sample records."
            )
        )
