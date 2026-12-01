from django.core.exceptions import ValidationError
from django.db import transaction

from .models import Pallet, WarehouseLocation


@transaction.atomic
def load_pallet(
    *,
    pallet_number,
    barcode,
    product_name,
    quantity,
    destination_code,
):
    destination = WarehouseLocation.objects.select_for_update().get(
        code=destination_code
    )

    if destination.is_transfer_point:
        raise ValidationError("A1 is a transfer point, not a storage location.")

    if Pallet.objects.filter(location=destination).exists():
        raise ValidationError("This storage location is already occupied.")

    if Pallet.objects.filter(pallet_number=pallet_number).exists():
        raise ValidationError("This pallet number already exists.")

    if Pallet.objects.filter(barcode=barcode).exists():
        raise ValidationError("This barcode already exists.")

    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")

    pallet = Pallet(
        pallet_number=pallet_number,
        barcode=barcode,
        product_name=product_name,
        quantity=quantity,
        location=destination,
    )
    pallet.full_clean()
    pallet.save()

    return pallet


@transaction.atomic
def unload_pallet(*, location_code):
    location = WarehouseLocation.objects.select_for_update().get(
        code=location_code
    )

    if location.is_transfer_point:
        raise ValidationError("A1 is not a storage location.")

    try:
        pallet = Pallet.objects.select_for_update().get(location=location)
    except Pallet.DoesNotExist:
        raise ValidationError("This storage location is already empty.")

    pallet_number = pallet.pallet_number

    # Unloading removes the pallet from warehouse stock.
    pallet.delete()

    return pallet_number