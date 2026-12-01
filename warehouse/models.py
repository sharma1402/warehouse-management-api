from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q


class WarehouseLocation(models.Model):

    class Column(models.TextChoices):
        A = "A", "A"
        B = "B", "B"
        C = "C", "C"
        D = "D", "D"
        E = "E", "E"

    row = models.PositiveSmallIntegerField()
    column = models.CharField(
        max_length=1,
        choices=Column.choices,
    )
    code = models.CharField(
        max_length=2,
        unique=True,
        editable=False,
    )
    is_transfer_point = models.BooleanField(default=False)

    class Meta:
        ordering = ["row", "column"]
        constraints = [
            models.UniqueConstraint(
                fields=["row", "column"],
                name="unique_warehouse_grid_position",
            ),
            models.CheckConstraint(
                condition=Q(row__gte=1) & Q(row__lte=5),
                name="warehouse_row_between_1_and_5",
            ),
        ]

    def save(self, *args, **kwargs):
        self.code = f"{self.column}{self.row}"
        self.is_transfer_point = self.code == "A1"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.code


class Pallet(models.Model):

    pallet_number = models.CharField(
        max_length=50,
        unique=True,
    )
    barcode = models.CharField(
        max_length=100,
        unique=True,
    )
    product_name = models.CharField(max_length=200)
    quantity = models.PositiveIntegerField()

    location = models.OneToOneField(
        WarehouseLocation,
        on_delete=models.PROTECT,
        related_name="pallet",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["pallet_number"]
        constraints = [
            models.CheckConstraint(
                condition=Q(quantity__gt=0),
                name="pallet_quantity_greater_than_zero",
            ),
        ]

    def clean(self):
        super().clean()

        if self.location_id and self.location.is_transfer_point:
            raise ValidationError({
                "location": "A1 is a transfer point, not a storage location."
            })

    def __str__(self):
        return f"{self.pallet_number} - {self.product_name}"