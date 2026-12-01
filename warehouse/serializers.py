from rest_framework import serializers

from .models import Pallet, WarehouseLocation


class PalletSerializer(serializers.ModelSerializer):
    location_code = serializers.CharField(
        source="location.code",
        read_only=True,
    )

    class Meta:
        model = Pallet
        fields = [
            "id",
            "pallet_number",
            "barcode",
            "product_name",
            "quantity",
            "location_code",
            "created_at",
            "updated_at",
        ]


class WarehouseLocationSerializer(serializers.ModelSerializer):
    occupied = serializers.SerializerMethodField()
    pallet = serializers.SerializerMethodField()

    class Meta:
        model = WarehouseLocation
        fields = [
            "id",
            "code",
            "row",
            "column",
            "is_transfer_point",
            "occupied",
            "pallet",
        ]

    def get_occupied(self, obj):
        return hasattr(obj, "pallet")

    def get_pallet(self, obj):
        try:
            pallet = obj.pallet
        except Pallet.DoesNotExist:
            return None

        return PalletSerializer(pallet).data


class LoadPalletSerializer(serializers.Serializer):
    pallet_number = serializers.CharField(max_length=50)
    barcode = serializers.CharField(max_length=100)
    product_name = serializers.CharField(max_length=200)
    quantity = serializers.IntegerField(min_value=1)
    destination_code = serializers.CharField(max_length=2)


class UnloadPalletSerializer(serializers.Serializer):
    location_code = serializers.CharField(max_length=2)