from django.core.management.base import BaseCommand
from shuttle.models import Shuttle


class Command(BaseCommand):
    help = "Create the initial warehouse shuttle if it does not exist."

    def handle(self, *args, **options):
        shuttle, created = Shuttle.objects.get_or_create(
            shuttle_id="SHUTTLE-001",
            defaults={
                "status": Shuttle.Status.IDLE,
                "battery_level": 100,
            },
        )

        if created:
            self.stdout.write(
                self.style.SUCCESS(
                    f"Created {shuttle.shuttle_id}"
                )
            )
        else:
            self.stdout.write(
                f"{shuttle.shuttle_id} already exists; no changes made."
            )
