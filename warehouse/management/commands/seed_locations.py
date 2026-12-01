from django.core.management.base import BaseCommand

from warehouse.models import WarehouseLocation


class Command(BaseCommand):
    help = "Create the 25 warehouse grid locations."

    def handle(self, *args, **options):
        columns = ["A", "B", "C", "D", "E"]
        created_count = 0

        for row in range(1, 6):
            for column in columns:
                code = f"{column}{row}"

                _, created = WarehouseLocation.objects.get_or_create(
                    code=code,
                    defaults={
                        "row": row,
                        "column": column,
                        "is_transfer_point": code == "A1",
                    },
                )

                if created:
                    created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Warehouse locations ready. "
                f"{created_count} newly created."
            )
        )