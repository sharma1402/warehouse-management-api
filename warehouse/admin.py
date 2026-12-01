from django.contrib import admin

from .models import Pallet, WarehouseLocation


@admin.register(WarehouseLocation)
class WarehouseLocationAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "row",
        "column",
        "is_transfer_point",
    )
    list_filter = ("is_transfer_point", "row")
    search_fields = ("code",)


@admin.register(Pallet)
class PalletAdmin(admin.ModelAdmin):
    list_display = (
        "pallet_number",
        "barcode",
        "product_name",
        "quantity",
        "location",
    )
    search_fields = (
        "pallet_number",
        "barcode",
        "product_name",
    )